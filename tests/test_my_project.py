import unittest

from src.my_project import validate_registration


class TestRegistraciya(unittest.TestCase):

    def test_pustoi_login(self):
        result, message = validate_registration(
            "",
            "Парол1!",
            "Парол1!"
        )

        self.assertFalse(result)
        self.assertEqual(message, "Логин не может быть пустым")

    def test_login_none(self):
        result, message = validate_registration(
            None,
            "Парол1!",
            "Парол1!"
        )

        self.assertFalse(result)
        self.assertEqual(message, "Логин не может быть пустым")

    def test_zapreshennyi_login_admin(self):
        result, message = validate_registration(
            "admin",
            "Парол1!",
            "Парол1!"
        )

        self.assertFalse(result)
        self.assertEqual(message, "Логин запрещен")

    def test_zapreshennyi_login_administrator(self):
        result, message = validate_registration(
            "administrator",
            "Парол1!",
            "Парол1!"
        )

        self.assertFalse(result)
        self.assertEqual(message, "Логин запрещен")

    def test_zapreshennyi_login_root(self):
        result, message = validate_registration(
            "root",
            "Парол1!",
            "Парол1!"
        )

        self.assertFalse(result)
        self.assertEqual(message, "Логин запрещен")

    def test_zapreshennyi_login_user(self):
        result, message = validate_registration(
            "user",
            "Парол1!",
            "Парол1!"
        )

        self.assertFalse(result)
        self.assertEqual(message, "Логин запрещен")

    def test_zapreshennyi_login_test(self):
        result, message = validate_registration(
            "test",
            "Парол1!",
            "Парол1!"
        )

        self.assertFalse(result)
        self.assertEqual(message, "Логин запрещен")

    def test_zapreshennyi_login_bolshimi_bukvami(self):
        result, message = validate_registration(
            "ADMIN",
            "Парол1!",
            "Парол1!"
        )

        self.assertFalse(result)
        self.assertEqual(message, "Логин запрещен")

    def test_pravilnyi_login_username(self):
        result, message = validate_registration(
            "user_123",
            "Парол1!",
            "Парол1!"
        )

        self.assertTrue(result)
        self.assertEqual(message, "")

    def test_username_rovno_pyat_simvolov(self):
        result, message = validate_registration(
            "abcde",
            "Парол1!",
            "Парол1!"
        )

        self.assertTrue(result)
        self.assertEqual(message, "")

    def test_username_slisherkom_korotkii(self):
        result, message = validate_registration(
            "abcd",
            "Парол1!",
            "Парол1!"
        )

        self.assertFalse(result)
        self.assertEqual(message, "Некорректный формат логина")

    def test_username_nedopustimyi_simvol(self):
        result, message = validate_registration(
            "abc-1",
            "Парол1!",
            "Парол1!"
        )

        self.assertFalse(result)
        self.assertEqual(message, "Некорректный формат логина")

    def test_pravilnyi_email(self):
        result, message = validate_registration(
            "test@example.com",
            "Парол1!",
            "Парол1!"
        )

        self.assertTrue(result)
        self.assertEqual(message, "")

    def test_nepravilnyi_email(self):
        result, message = validate_registration(
            "test@example",
            "Парол1!",
            "Парол1!"
        )

        self.assertFalse(result)
        self.assertEqual(message, "Некорректный формат логина")

    def test_pravilnyi_telefon(self):
        result, message = validate_registration(
            "+7-999-123-4567",
            "Парол1!",
            "Парол1!"
        )

        self.assertTrue(result)
        self.assertEqual(message, "")

    def test_nepravilnyi_telefon(self):
        result, message = validate_registration(
            "+7-999-123-456",
            "Парол1!",
            "Парол1!"
        )

        self.assertFalse(result)
        self.assertEqual(message, "Некорректный формат логина")

    def test_parol_slisherkom_korotkii(self):
        result, message = validate_registration(
            "user_123",
            "Пар1!",
            "Пар1!"
        )

        self.assertFalse(result)
        self.assertEqual(message, "Пароль должен содержать минимум 7 символов")

    def test_parol_soderzhit_nedopustimye_simvoly(self):
        result, message = validate_registration(
            "user_123",
            "Пароль1a",
            "Пароль1a"
        )

        self.assertFalse(result)
        self.assertEqual(message, "Пароль содержит недопустимые символы")

    def test_parol_bez_zaglavnoi_bukvy(self):
        result, message = validate_registration(
            "user_123",
            "парол1!",
            "парол1!"
        )

        self.assertFalse(result)
        self.assertEqual(message, "Пароль должен содержать заглавную букву")

    def test_parol_bez_strochnoy_bukvy(self):
        result, message = validate_registration(
            "user_123",
            "ПАРОЛ1!",
            "ПАРОЛ1!"
        )

        self.assertFalse(result)
        self.assertEqual(message, "Пароль должен содержать строчную букву")

    def test_parol_bez_cifry(self):
        result, message = validate_registration(
            "user_123",
            "Пароль!",
            "Пароль!"
        )

        self.assertFalse(result)
        self.assertEqual(message, "Пароль должен содержать цифру")

    def test_parol_bez_specialnogo_simvola(self):
        result, message = validate_registration(
            "user_123",
            "Пароль1",
            "Пароль1"
        )

        self.assertFalse(result)
        self.assertEqual(message, "Пароль должен содержать специальный символ")

    def test_paroli_ne_sovpadayut(self):
        result, message = validate_registration(
            "user_123",
            "Парол1!",
            "Парол2!"
        )

        self.assertFalse(result)
        self.assertEqual(message, "Пароли не совпадают")

    def test_pravilnaya_registraciya(self):
        result, message = validate_registration(
            "user_123",
            "Парол1!",
            "Парол1!"
        )

        self.assertTrue(result)
        self.assertEqual(message, "")

    def test_pravilnaya_registraciya_po_telefonu(self):
        result, message = validate_registration(
            "+7-999-123-4567",
            "Парол1!",
            "Парол1!"
        )

        self.assertTrue(result)
        self.assertEqual(message, "")


if __name__ == "__main__":
    unittest.main()