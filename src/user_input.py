from abc import ABC, abstractmethod


class UserInput(ABC):
    """Интерфейс взаимодействия с пользователем."""

    @abstractmethod
    def get_data(self):
        """Возвращает кортеж (логин, пароль, подтверждение пароля)."""


class ConsoleInput(UserInput):
    """Получение данных от пользователя через консоль."""

    def get_data(self):
        login = input("Введите логин: ")
        password = input("Введите пароль: ")
        password_confirmation = input("Повторите пароль: ")
        return login, password, password_confirmation
