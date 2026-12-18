
import sqlite3
import os
import tempfile

# Use a writable temporary directory
DATA_DIR = os.path.join(tempfile.gettempdir(), "docmanager_data")

# Create the directory if it does not exist
os.makedirs(DATA_DIR, exist_ok=True)

# Database location
DB_PATH = os.path.join(DATA_DIR, "documents.db")


def get_connection():
    """Create and return a database connection."""
    os.makedirs(DATA_DIR, exist_ok=True)

    conn = sqlite3.connect(DB_PATH)
    return conn


def init_db():
    """Initialize the database and create required tables."""
    conn = get_connection()

    try:
        cursor = conn.cursor()

        # Create documents table
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS documents (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                filename TEXT NOT NULL,
                path TEXT NOT NULL,
                tags TEXT,
                description TEXT,
                lecture_date TEXT,
                upload_date TEXT
            )
        """)

        # Create app visits table
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS app_visits (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                visit_date TEXT
            )
        """)

        # Create page visits table
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS page_visits (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                document_id INTEGER,
                page_number INTEGER,
                visit_date TEXT,
                FOREIGN KEY (document_id) REFERENCES documents(id)
            )
        """)

        conn.commit()

    finally:
        conn.close()
