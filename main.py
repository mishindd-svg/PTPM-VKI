import hashlib
import logging
import sys

from registration import validate_registration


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

