import unittest

from src.database import DatabaseRepository


class TestDatabaseRepository(unittest.TestCase):
    """Тесты репозитория БД. Каждый тест работает со своей базой в памяти."""

    def setUp(self):
        self.repo = DatabaseRepository(":memory:")
        self.repo.add(1, "ivan", "<p>Первое сообщение</p>")

    def tearDown(self):
        self.repo.close()

    # --- add ---
    def test_add_uspeshno_dobavlyaet_zapis(self):
        self.assertTrue(self.repo.add(2, "olga", "Привет"))
        self.assertEqual(self.repo.get_by_id(2), {"id": 2, "name": "olga", "message": "Привет"})

    def test_add_povtornyy_id_vyzyvaet_oshibku(self):
        with self.assertRaises(ValueError):
            self.repo.add(1, "olga", "Другое сообщение")

    def test_add_slishkom_dlinnyy_login_vyzyvaet_oshibku(self):
        self.assertTrue(self.repo.add(3, "a" * 256, "ok"))  # граница: 256 символов можно
        with self.assertRaises(ValueError):
            self.repo.add(4, "a" * 257, "ok")

    def test_add_slishkom_dlinnoe_soobshchenie_vyzyvaet_oshibku(self):
        self.assertTrue(self.repo.add(3, "olga", "x" * 8096))  # граница: 8096 символов можно
        with self.assertRaises(ValueError):
            self.repo.add(4, "olga", "x" * 8097)

    def test_add_nevernye_tipy_vyzyvayut_oshibku(self):
        with self.assertRaises(TypeError):
            self.repo.add("5", "olga", "текст")
        with self.assertRaises(TypeError):
            self.repo.add(5, 123, "текст")
        with self.assertRaises(ValueError):
            self.repo.add(5, "", "текст")

    # --- get_by_id ---
    def test_get_by_id_vozvrashchaet_zapis(self):
        self.assertEqual(
            self.repo.get_by_id(1), {"id": 1, "name": "ivan", "message": "<p>Первое сообщение</p>"}
        )

    def test_get_by_id_nesushchestvuyushchiy_vozvrashchaet_none(self):
        self.assertIsNone(self.repo.get_by_id(999))

    # --- get_by_name ---
    def test_get_by_name_vozvrashchaet_vse_zapisi_polzovatelya(self):
        self.repo.add(2, "olga", "Ответ")
        self.repo.add(3, "ivan", "Спасибо")
        result = self.repo.get_by_name("ivan")
        self.assertEqual([item["id"] for item in result], [1, 3])

    def test_get_by_name_neizvestnyy_polzovatel_pustoy_spisok(self):
        self.assertEqual(self.repo.get_by_name("nobody"), [])

    # --- update ---
    def test_update_izmenyaet_soobshchenie(self):
        self.assertTrue(self.repo.update(1, "Новый текст"))
        self.assertEqual(self.repo.get_by_id(1)["message"], "Новый текст")

    def test_update_nesushchestvuyushchiy_id_vozvrashchaet_false(self):
        self.assertFalse(self.repo.update(999, "Новый текст"))
        self.assertIsNone(self.repo.get_by_id(999))

    def test_update_slishkom_dlinnoe_soobshchenie_vyzyvaet_oshibku(self):
        with self.assertRaises(ValueError):
            self.repo.update(1, "x" * 8097)
        self.assertEqual(self.repo.get_by_id(1)["message"], "<p>Первое сообщение</p>")

    # --- delete ---
    def test_delete_udalyaet_zapis(self):
        self.assertTrue(self.repo.delete(1))
        self.assertIsNone(self.repo.get_by_id(1))

    def test_delete_nesushchestvuyushchiy_id_vozvrashchaet_false(self):
        self.assertFalse(self.repo.delete(999))
        self.assertIsNotNone(self.repo.get_by_id(1))


if __name__ == "__main__":
    unittest.main()
