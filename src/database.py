import sqlite3

MAX_NAME_LENGTH = 256
MAX_MESSAGE_LENGTH = 8096


class DatabaseRepository:
    """Работа с таблицей comments в базе SQLite."""

    def __init__(self, db_path):
        self.connection = sqlite3.connect(db_path)
        self.connection.row_factory = sqlite3.Row
        self.connection.execute(
            "CREATE TABLE IF NOT EXISTS comments ("
            "id INTEGER PRIMARY KEY, "
            f"name TEXT NOT NULL CHECK (length(name) <= {MAX_NAME_LENGTH}), "
            f"message TEXT NOT NULL CHECK (length(message) <= {MAX_MESSAGE_LENGTH}))"
        )
        self.connection.commit()

    @staticmethod
    def _check_id(comment_id):
        if not isinstance(comment_id, int) or isinstance(comment_id, bool):
            raise TypeError("id должен быть целым числом")

    @staticmethod
    def _check_text(value, field, max_length):
        if not isinstance(value, str):
            raise TypeError(f"{field} должен быть строкой")
        if not value:
            raise ValueError(f"{field} не может быть пустым")
        if len(value) > max_length:
            raise ValueError(f"{field} длиннее {max_length} символов")

    def get_by_id(self, comment_id):
        self._check_id(comment_id)
        row = self.connection.execute(
            "SELECT id, name, message FROM comments WHERE id = ?", (comment_id,)
        ).fetchone()
        return dict(row) if row else None

    def get_by_name(self, username):
        self._check_text(username, "name", MAX_NAME_LENGTH)
        rows = self.connection.execute(
            "SELECT id, name, message FROM comments WHERE name = ? ORDER BY id",
            (username,)
        ).fetchall()
        return [dict(row) for row in rows]

    def add(self, comment_id, username, message):
        self._check_id(comment_id)
        self._check_text(username, "name", MAX_NAME_LENGTH)
        self._check_text(message, "message", MAX_MESSAGE_LENGTH)
        try:
            self.connection.execute(
                "INSERT INTO comments (id, name, message) VALUES (?, ?, ?)",
                (comment_id, username, message)
            )
        except sqlite3.IntegrityError:
            raise ValueError(f"Комментарий с id={comment_id} уже существует")
        self.connection.commit()
        return True

    def update(self, comment_id, new_message):
        self._check_id(comment_id)
        self._check_text(new_message, "message", MAX_MESSAGE_LENGTH)
        cursor = self.connection.execute(
            "UPDATE comments SET message = ? WHERE id = ?", (new_message, comment_id)
        )
        self.connection.commit()
        return cursor.rowcount == 1

    def delete(self, comment_id):
        self._check_id(comment_id)
        cursor = self.connection.execute(
            "DELETE FROM comments WHERE id = ?", (comment_id,)
        )
        self.connection.commit()
        return cursor.rowcount == 1

    def close(self):
        self.connection.close()
