import os
import unittest
from unittest.mock import Mock

from src.database import DatabaseRepository
from src.parser import ForumParser

FIXTURE = os.path.join(os.path.dirname(__file__), "fixtures", "forum_page.html")


def read_fixture():
    with open(FIXTURE, encoding="utf-8") as file:
        return file.read()


class TestForumParser(unittest.TestCase):
    """Тесты парсера на сохраненном слепке страницы (без доступа в интернет)."""

    def setUp(self):
        self.parser = ForumParser()
        self.posts = self.parser.parse_html(read_fixture())

    def test_parser_nahodit_vse_soobshcheniya_s_id_i_avtorami(self):
        self.assertEqual(
            [(post["id"], post["name"]) for post in self.posts],
            [(100001, "student_ivan"), (100002, "helper_olga"), (100003, "student_ivan")],
        )

    def test_parser_sohranyaet_html_razmetku_teksta(self):
        first = self.posts[0]["message"]
        self.assertIn("<b>CSV-файл</b>", first)
        self.assertNotIn("Отредактировано", first)  # служебная пометка не попадает в текст
        self.assertIn("<blockquote>", self.posts[2]["message"])

    def test_parser_pustaya_stranica_daet_pustoy_spisok(self):
        self.assertEqual(self.parser.parse_html("<html><body><p>Нет сообщений</p></body></html>"), [])

    def test_parse_page_skachivaet_stranicu_s_user_agent(self):
        session = Mock()
        session.get.return_value.text = read_fixture()
        parser = ForumParser(session=session)

        posts = parser.parse_page("https://python.su/forum/topic/1/")

        self.assertEqual(len(posts), 3)
        headers = session.get.call_args.kwargs["headers"]
        self.assertIn("User-Agent", headers)
        session.get.return_value.raise_for_status.assert_called_once()

    def test_save_to_db_sohranyaet_soobshcheniya_v_bazu(self):
        repo = DatabaseRepository(":memory:")
        self.addCleanup(repo.close)

        self.assertEqual(self.parser.save_to_db(self.posts, repo), 3)
        self.assertEqual(self.parser.save_to_db(self.posts, repo), 3)  # повторно — без ошибок

        self.assertEqual(len(repo.get_by_name("student_ivan")), 2)
        self.assertEqual(repo.get_by_id(100002)["name"], "helper_olga")


if __name__ == "__main__":
    unittest.main()
