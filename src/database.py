import sqlite3


class RegistrationDatabase:
    """Класс работы с базой данных SQLite."""

    def __init__(self, db_path="registrations.db"):
        self.connection = sqlite3.connect(db_path)
        self.connection.execute(
            "CREATE TABLE IF NOT EXISTS registrations ("
            "login TEXT, "
            "password TEXT, "
            "password_confirmation TEXT, "
            "result INTEGER, "
            "error_message TEXT, "
            "PRIMARY KEY (login, password, password_confirmation))"
        )
        self.connection.commit()

    def add(self, login, password, password_confirmation, result, error_message):
        self.connection.execute(
            "INSERT INTO registrations VALUES (?, ?, ?, ?, ?)",
            (login, password, password_confirmation, int(result), error_message)
        )
        self.connection.commit()

    def get(self, login, password, password_confirmation):
        row = self.connection.execute(
            "SELECT result, error_message FROM registrations "
            "WHERE login = ? AND password = ? AND password_confirmation = ?",
            (login, password, password_confirmation)
        ).fetchone()
        if row is None:
            return None
        return bool(row[0]), row[1]

    def delete(self, login, password, password_confirmation):
        self.connection.execute(
            "DELETE FROM registrations "
            "WHERE login = ? AND password = ? AND password_confirmation = ?",
            (login, password, password_confirmation)
        )
        self.connection.commit()
