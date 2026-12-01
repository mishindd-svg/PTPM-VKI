from src.database import DatabaseRepository
from src.parser import ForumParser

URL = "https://python.su/forum/topic/29987/"


def main(url=URL, db_path="forum.db"):
    repository = DatabaseRepository(db_path)
    parser = ForumParser()
    comments = parser.parse_page(url)
    saved = parser.save_to_db(comments, repository)
    for comment in comments:
        print(comment["id"], comment["name"])
    print(f"Сохранено сообщений: {saved}")
    repository.close()


if __name__ == "__main__":
    main()
