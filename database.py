import sqlite3
import os

from werkzeug.security import generate_password_hash, check_password_hash

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATABASE_PATH = os.path.join(BASE_DIR, "database", "faq.db")


def get_connection():
    connection = sqlite3.connect(DATABASE_PATH)
    connection.row_factory = sqlite3.Row
    return connection


def create_tables():

    os.makedirs(os.path.dirname(DATABASE_PATH), exist_ok=True)

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS faqs (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            question TEXT NOT NULL,
            answer TEXT NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS admins (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE NOT NULL,
            password TEXT NOT NULL
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS chat_history (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_message TEXT NOT NULL,
            bot_response TEXT NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)

    # Create default administrator if one does not exist
    cursor.execute(
        "SELECT id FROM admins WHERE username = ?",
        ("admin",)
    )

    if cursor.fetchone() is None:

        password_hash = generate_password_hash("Admin@1234")

        cursor.execute(
            "INSERT INTO admins (username, password) VALUES (?, ?)",
            ("admin", password_hash)
        )

    connection.commit()
    connection.close()


def verify_admin(username, password):

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute(
        "SELECT * FROM admins WHERE username = ?",
        (username,)
    )

    admin = cursor.fetchone()
    connection.close()

    if admin and check_password_hash(admin["password"], password):
        return True

    return False


def add_faq(question, answer):

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute(
        "INSERT INTO faqs (question, answer) VALUES (?, ?)",
        (question, answer)
    )

    connection.commit()
    connection.close()


def get_all_faqs():

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("SELECT * FROM faqs ORDER BY id DESC")

    faqs = cursor.fetchall()

    connection.close()

    return faqs


def get_faq_by_id(faq_id):

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute(
        "SELECT * FROM faqs WHERE id = ?",
        (faq_id,)
    )

    faq = cursor.fetchone()

    connection.close()

    return faq


def update_faq(faq_id, question, answer):

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute(
        """
        UPDATE faqs
        SET question = ?, answer = ?
        WHERE id = ?
        """,
        (question, answer, faq_id)
    )

    connection.commit()
    connection.close()


def delete_faq(faq_id):

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute(
        "DELETE FROM faqs WHERE id = ?",
        (faq_id,)
    )

    connection.commit()
    connection.close()


def save_chat(user_message, bot_response):

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute(
        """
        INSERT INTO chat_history (user_message, bot_response)
        VALUES (?, ?)
        """,
        (user_message, bot_response)
    )

    connection.commit()
    connection.close()


def get_chat_history(limit=50):

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute(
        """
        SELECT * FROM chat_history
        ORDER BY id DESC
        LIMIT ?
        """,
        (limit,)
    )

    history = cursor.fetchall()

    connection.close()

    return history


def get_dashboard_stats():

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("SELECT COUNT(*) FROM faqs")
    faq_count = cursor.fetchone()[0]

    cursor.execute("SELECT COUNT(*) FROM chat_history")
    chat_count = cursor.fetchone()[0]

    cursor.execute("SELECT COUNT(*) FROM admins")
    admin_count = cursor.fetchone()[0]

    connection.close()

    return {
        "faqs": faq_count,
        "chats": chat_count,
        "admins": admin_count
    }