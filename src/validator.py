import re


BLACKLIST = {
    "admin",
    "administrator",
    "root",
    "user",
    "test"
}


class RegistrationValidator:
    """Класс вычислений: проверка регистрации из Лабораторной работы №1."""

    def validate(self, login, password, password_confirmation):
        if not login:
            return False, "Логин не может быть пустым"

        if login.lower() in BLACKLIST:
            return False, "Логин запрещен"

        phone_pattern = r"^\+\d-\d{3}-\d{3}-\d{4}$"
        email_pattern = r"^[^@\s]+@[^@\s]+\.[^@\s]+$"
        username_pattern = r"^[A-Za-z0-9_]{5,}$"

        if not (
            re.fullmatch(phone_pattern, login)
            or re.fullmatch(email_pattern, login)
            or re.fullmatch(username_pattern, login)
        ):
            return False, "Некорректный формат логина"

        if len(password) < 7:
            return False, "Пароль должен содержать минимум 7 символов"

        password_pattern = (
            r"^[А-Яа-яЁё0-9!@#$%^&*()_+\-=\[\]{};:'\",.<>/?\\|~]+$"
        )

        if not re.fullmatch(password_pattern, password):
            return False, "Пароль содержит недопустимые символы"

        if not re.search(r"[А-ЯЁ]", password):
            return False, "Пароль должен содержать заглавную букву"

        if not re.search(r"[а-яё]", password):
            return False, "Пароль должен содержать строчную букву"

        if not re.search(r"\d", password):
            return False, "Пароль должен содержать цифру"

        if not re.search(
            r"[!@#$%^&*()_+\-=\[\]{};:'\",.<>/?\\|~]",
            password
        ):
            return False, "Пароль должен содержать специальный символ"

        if password != password_confirmation:
            return False, "Пароли не совпадают"

        return True, ""
