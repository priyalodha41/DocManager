
import sqlite3
import os

# Get the project's root directory
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# Create an absolute path for the data directory
DATA_DIR = os.path.join(BASE_DIR, "data")

# Automatically create the directory if it doesn't exist
os.makedirs(DATA_DIR, exist_ok=True)

# Database location
DB_PATH = os.path.join(DATA_DIR, "documents.db")


def get_connection():
    return sqlite3.connect(DB_PATH)


def init_db():
    conn = get_connection()
    cursor = conn.cursor()

    # Keep your existing CREATE TABLE IF NOT EXISTS statements here

    conn.commit()
    conn.close()
