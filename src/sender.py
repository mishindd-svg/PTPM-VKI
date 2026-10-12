from abc import ABC, abstractmethod


class Sender(ABC):
    """Интерфейс сторонней зависимости (внешнего сервера)."""

    @abstractmethod
    def send(self, message):
        """Передает строку-результат внешнему сервису."""


class EmailSender(Sender):
    """Имитация отправки результата на email-сервер."""

    def send(self, message):
        print(f"[EMAIL] Отправлено: {message}")
