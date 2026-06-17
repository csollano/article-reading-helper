import sqlite3
from datetime import datetime
from pathlib import Path

from .schema import CREATE_ARTICLES_TABLE


DATABASE_PATH = Path(__file__).resolve().parents[2] / "data" / "reader.db"


def get_connection():
    DATABASE_PATH.parent.mkdir(exist_ok=True)
    return sqlite3.connect(DATABASE_PATH)


def setup_database():
    with get_connection() as connection:
        connection.execute(CREATE_ARTICLES_TABLE)


def article_has_been_selected(article):
    with get_connection() as connection:
        result = connection.execute(
            "SELECT 1 FROM articles WHERE link = ?",
            (article["link"],),
        ).fetchone()

    return result is not None


def save_selected_article(article):
    with get_connection() as connection:
        connection.execute(
            """
            INSERT OR IGNORE INTO articles (title, link, source, date_selected)
            VALUES (?, ?, ?, ?)
            """,
            (
                article["title"],
                article["link"],
                article["source"],
                datetime.now().isoformat(timespec="seconds"),
            ),
        )
