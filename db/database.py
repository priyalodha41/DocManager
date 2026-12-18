
import sqlite3
import os

# Get the project root directory
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# Create the data directory path
DATA_DIR = os.path.join(BASE_DIR, "data")

# Ensure the data directory exists
os.makedirs(DATA_DIR, exist_ok=True)

# Absolute database path
DB_PATH = os.path.join(DATA_DIR, "documents.db")


def get_connection():
    return sqlite3.connect(DB_PATH)


def init_db():
    conn = get_connection()
    cursor = conn.cursor()

    # Document table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS documents (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT,
            path TEXT,
            thumbnail_path TEXT,
            tags TEXT,
            description TEXT,
            upload_date TEXT,
            lecture_date TEXT,
            total_pages INTEGER
        )
    """)

    # Application visits table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS app_visits (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            event_type TEXT,
            timestamp TEXT
        )
    """)

    # Page visits table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS page_visits (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            document_id INTEGER,
            page_number INTEGER,
            timestamp TEXT
        )
    """)

    conn.commit()
    conn.close()
