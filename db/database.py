
import sqlite3
import os
import tempfile


# ==================================================
# DATABASE CONFIGURATION
# ==================================================

DATA_DIR = os.path.join(
    tempfile.gettempdir(),
    "docmanager_data"
)

DB_PATH = os.path.join(
    DATA_DIR,
    "documents.db"
)


# ==================================================
# DATABASE CONNECTION
# ==================================================

def get_connection():

    try:
        os.makedirs(DATA_DIR, exist_ok=True)

        print("========== DATABASE DIAGNOSTICS ==========")
        print("DATA_DIR:", repr(DATA_DIR))
        print("DB_PATH:", repr(DB_PATH))
        print("Directory exists:", os.path.isdir(DATA_DIR))
        print("Directory writable:", os.access(DATA_DIR, os.W_OK))

        test_file = os.path.join(DATA_DIR, "test.txt")

        with open(test_file, "w") as f:
            f.write("Database directory test successful")

        print("File write test: SUCCESS")

        conn = sqlite3.connect(
            DB_PATH,
            timeout=30,
            check_same_thread=False
        )

        conn.execute("PRAGMA foreign_keys = ON")

        print("SQLite connection: SUCCESS")
        print("==========================================")

        return conn

    except Exception as e:

        print("========== DATABASE ERROR ==========")
        print("Error type:", type(e).__name__)
        print("Error details:", repr(e))
        print("Database path:", repr(DB_PATH))
        print("====================================")

        raise

    try:

        os.makedirs(DATA_DIR, exist_ok=True)
        print("DATA_DIR:", DATA_DIR)
        print("DB_PATH:", DB_PATH)
        print("Directory exists:", os.path.exists(DATA_DIR))
        print("Directory writable:", os.access(DATA_DIR, os.W_OK))

        test_file = os.path.join(DATA_DIR, "test.txt")

        with open(test_file, "w") as f:
            f.write("Database directory test successful")

        print("File write test: SUCCESS")

        conn = sqlite3.connect(
            DB_PATH,
            timeout=30,
            check_same_thread=False
        )

        conn.execute("PRAGMA foreign_keys = ON")

        return conn

    except sqlite3.Error as e:

        raise RuntimeError(
            f"Database connection failed: {e}"
        ) from e


# ==================================================
# DATABASE INITIALIZATION
# ==================================================

def init_db():

    conn = get_connection()

    try:

        cursor = conn.cursor()

        # --------------------------------------------------
        # DOCUMENTS TABLE
        # --------------------------------------------------

        cursor.execute("""
            CREATE TABLE IF NOT EXISTS documents (

                id INTEGER PRIMARY KEY AUTOINCREMENT,

                name TEXT NOT NULL,

                path TEXT NOT NULL,

                thumbnail_path TEXT,

                tags TEXT,

                description TEXT,

                upload_date TEXT,

                lecture_date TEXT,

                total_pages INTEGER

            )
        """)


        # --------------------------------------------------
        # APP VISITS TABLE
        # --------------------------------------------------

        cursor.execute("""
            CREATE TABLE IF NOT EXISTS app_visits (

                id INTEGER PRIMARY KEY AUTOINCREMENT,

                event_type TEXT,

                timestamp TEXT

            )
        """)


        # --------------------------------------------------
        # PAGE VISITS TABLE
        # --------------------------------------------------

        cursor.execute("""
            CREATE TABLE IF NOT EXISTS page_visits (

                id INTEGER PRIMARY KEY AUTOINCREMENT,

                document_id INTEGER,

                page_number INTEGER,

                timestamp TEXT,

                FOREIGN KEY (document_id)
                REFERENCES documents(id)

            )
        """)

        conn.commit()

        print("Database initialized successfully!")

    except sqlite3.Error as e:

        conn.rollback()

        raise RuntimeError(
            f"Database initialization failed: {e}"
        ) from e

    finally:

        conn.close()
