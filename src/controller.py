class Controller:
    """Класс-контроллер: бизнес-логика сквозного сценария регистрации."""

    def __init__(self, validator, database, user_input, sender):
        self.validator = validator
        self.database = database
        self.user_input = user_input
        self.sender = sender

    def run(self):
        # 1. Запрашиваем данные у пользователя
        login, password, password_confirmation = self.user_input.get_data()

        # 2. Ищем запись в БД; если её нет — вычисляем и сохраняем
        record = self.database.get(login, password, password_confirmation)
        if record is None:
            result, error_message = self.validator.validate(
                login, password, password_confirmation
            )
            self.database.add(
                login, password, password_confirmation, result, error_message
            )
        else:
            result, error_message = record

        # 3. Отправляем строку-результат сторонней зависимости
        if result:
            message = f"Регистрация {login}: успешно"
        else:
            message = f"Регистрация {login}: ошибка - {error_message}"
        self.sender.send(message)

        # 4. Возвращаем результат
        return result, error_message
