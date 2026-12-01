import requests
from bs4 import BeautifulSoup

from src.database import MAX_MESSAGE_LENGTH, MAX_NAME_LENGTH


class ForumParser:
    """Парсер тем форума python.su (движок DjangoBB)."""

    HEADERS = {
        "User-Agent": (
            "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
            "(KHTML, like Gecko) Chrome/131.0 Safari/537.36"
        ),
        "Accept-Language": "ru-RU,ru;q=0.9",
    }

    def __init__(self, session=None, timeout=10):
        self.session = session or requests.Session()
        self.timeout = timeout

    def download(self, url):
        """Скачивает HTML-код страницы."""
        response = self.session.get(url, headers=self.HEADERS, timeout=self.timeout)
        response.raise_for_status()
        response.encoding = "utf-8"
        return response.text

    def parse_html(self, html):
        """Находит на странице все сообщения: id, логин автора и текст."""
        soup = BeautifulSoup(html, "lxml")
        result = []
        for post in soup.select("div.blockpost[id^=p]"):
            author = post.select_one("strong.username")
            body = post.select_one("div.postmsg")
            if author is None or body is None:
                continue
            for edit_note in body.select(".postedit"):
                edit_note.decompose()
            result.append({
                "id": int(post["id"][1:]),  # id="p163142" -> 163142
                "name": author.get_text(strip=True)[:MAX_NAME_LENGTH],
                "message": body.decode_contents().strip()[:MAX_MESSAGE_LENGTH],
            })
        return result

    def parse_page(self, url):
        """Скачивает страницу и возвращает список найденных сообщений."""
        return self.parse_html(self.download(url))

    def save_to_db(self, parsed_data, repository):
        """Сохраняет сообщения в БД. Уже сохраненные сообщения обновляет."""
        saved = 0
        for item in parsed_data:
            if repository.get_by_id(item["id"]) is None:
                repository.add(item["id"], item["name"], item["message"])
            else:
                repository.update(item["id"], item["message"])
            saved += 1
        return saved
