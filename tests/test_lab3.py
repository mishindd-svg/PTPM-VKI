import unittest
from unittest.mock import Mock, patch

from src.controller import Controller
from src.database import RegistrationDatabase
from src.sender import EmailSender, Sender
from src.user_input import ConsoleInput, UserInput
from src.validator import RegistrationValidator

LOGIN = "denis_1"
PASSWORD = "Пароль1!"


class TestIntegraciya(unittest.TestCase):
    """Интеграционные тесты: настоящие валидатор и БД работают вместе через Controller.
    Ввод пользователя и внешний сервер заменены заглушками (Mock)."""

    def setUp(self):
        self.database = RegistrationDatabase(":memory:")
        self.addCleanup(self.database.connection.close)
        self.validator = Mock(wraps=RegistrationValidator())  # настоящий класс + подсчет вызовов
        self.user_input = Mock(spec=UserInput)                 # заглушка ввода пользователя
        self.sender = Mock(spec=Sender)                        # заглушка email-сервера
        self.controller = Controller(
            self.validator, self.database, self.user_input, self.sender
        )

    def test_novye_dannye_proveryayutsya_i_sohranyayutsya_v_bd(self):
        self.user_input.get_data.return_value = (LOGIN, PASSWORD, PASSWORD)

        result = self.controller.run()

        self.assertEqual(result, (True, ""))
        self.assertEqual(self.database.get(LOGIN, PASSWORD, PASSWORD), (True, ""))
        self.sender.send.assert_called_once_with("Регистрация denis_1: успешно")

    def test_povtornye_dannye_berutsya_iz_bd(self):
        self.user_input.get_data.return_value = ("admin", PASSWORD, PASSWORD)

        first = self.controller.run()
        second = self.controller.run()

        self.assertEqual(first, (False, "Логин запрещен"))
        self.assertEqual(second, first)
        self.validator.validate.assert_called_once()  # второй раз результат взят из БД
        self.sender.send.assert_called_with("Регистрация admin: ошибка - Логин запрещен")

    def test_vse_pravila_validatora_cherez_controller(self):
        cases = [
            (("", PASSWORD, PASSWORD), "Логин не может быть пустым"),
            (("dd", PASSWORD, PASSWORD), "Некорректный формат логина"),
            (("+7-913-123-4567", PASSWORD, PASSWORD), ""),
            (("denis@mail.ru", PASSWORD, PASSWORD), ""),
            ((LOGIN, "Па1!", "Па1!"), "Пароль должен содержать минимум 7 символов"),
            ((LOGIN, "Password1!", "Password1!"), "Пароль содержит недопустимые символы"),
            ((LOGIN, "пароль1!", "пароль1!"), "Пароль должен содержать заглавную букву"),
            ((LOGIN, "ПАРОЛЬ1!", "ПАРОЛЬ1!"), "Пароль должен содержать строчную букву"),
            ((LOGIN, "Пароль!!", "Пароль!!"), "Пароль должен содержать цифру"),
            ((LOGIN, "Пароль12", "Пароль12"), "Пароль должен содержать специальный символ"),
            ((LOGIN, PASSWORD, "Пароль2!"), "Пароли не совпадают"),
        ]
        for data, expected_error in cases:
            with self.subTest(data=data):
                self.user_input.get_data.return_value = data
                result = self.controller.run()
                self.assertEqual(result, (expected_error == "", expected_error))
                self.assertEqual(self.database.get(*data), result)


class TestModuli(unittest.TestCase):
    """Модульные тесты классов БД, ввода и отправки."""

    def test_bd_dobavlenie_poluchenie_udalenie(self):
        database = RegistrationDatabase(":memory:")
        self.addCleanup(database.connection.close)
        database.add(LOGIN, PASSWORD, PASSWORD, True, "")
        self.assertEqual(database.get(LOGIN, PASSWORD, PASSWORD), (True, ""))

        database.delete(LOGIN, PASSWORD, PASSWORD)
        self.assertIsNone(database.get(LOGIN, PASSWORD, PASSWORD))

    def test_konsolnyy_vvod_i_otpravka_email(self):
        with patch("builtins.input", side_effect=[LOGIN, PASSWORD, PASSWORD]):
            data = ConsoleInput().get_data()
        with patch("builtins.print") as print_stub:
            EmailSender().send("Регистрация denis_1: успешно")

        self.assertEqual(data, (LOGIN, PASSWORD, PASSWORD))
        print_stub.assert_called_once_with("[EMAIL] Отправлено: Регистрация denis_1: успешно")


if __name__ == "__main__":
    unittest.main()
