import hashlib
import logging
import re
import sys


BLACKLIST = {
    "admin",
    "administrator",
    "root",
    "user",
    "test"
}


def validate_registration(login, password, password_confirmation):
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


log_format = "%(asctime)s | [%(levelname)-7s] | %(message)s"
date_format = "%Y-%m-%d %H:%M:%S"

logging.basicConfig(
    level=logging.DEBUG,
    format=log_format,
    datefmt=date_format,
    handlers=[
        logging.StreamHandler(sys.stdout),
        logging.FileHandler("logs/file_txt.log", encoding="utf-8")
    ]
)

logging.info("Логгер успешно сконфигурирован")
logging.info("Приложение запущено")


def mask_password(password):
    return hashlib.sha256(password.encode("utf-8")).hexdigest()


def main():
    login = input("Введите логин: ")
    password = input("Введите пароль: ")
    password_confirmation = input("Повторите пароль: ")

    logging.debug(
        f"Параметры запроса: login={login}, "
        f"password={mask_password(password)}, "
        f"password_confirmation={mask_password(password_confirmation)}"
    )

    try:
        result, message = validate_registration(
            login,
            password,
            password_confirmation
        )

        if result:
            logging.info(
                f"Успешный запрос: login={login}, result={result}"
            )
            print("Регистрация успешно выполнена.")
        else:
            logging.error(
                f"Неуспешный запрос: login={login}, error={message}"
            )
            print(f"Ошибка: {message}")

    except (ValueError, TypeError, AttributeError):
        logging.exception("Ошибка при выполнении регистрации")
        print("Произошла ошибка при обработке регистрации.")


if __name__ == "__main__":
    main()