
from datetime import datetime
from db.database import get_connection


class AnalyticsService:

    # ==================================================
    # RECORD APPLICATION VISIT
    # ==================================================

    def record_app_visit(self, event_type):

        conn = get_connection()

        try:

            cursor = conn.cursor()

            cursor.execute("""
                INSERT INTO app_visits (
                    event_type,
                    timestamp
                )
                VALUES (?, ?)
            """, (
                event_type,
                datetime.now().isoformat()
            ))

            conn.commit()

        finally:
            conn.close()


    # ==================================================
    # GET APPLICATION VISITS
    # ==================================================

    def get_app_visits(self):

        conn = get_connection()

        try:

            cursor = conn.cursor()

            cursor.execute("""
                SELECT event_type, COUNT(*)
                FROM app_visits
                GROUP BY event_type
            """)

            return cursor.fetchall()

        finally:
            conn.close()


    # ==================================================
    # RECORD PAGE VISIT
    # ==================================================

    def record_page_visit(self, document_id, page_number):

        conn = get_connection()

        try:

            cursor = conn.cursor()

            cursor.execute("""
                INSERT INTO page_visits (
                    document_id,
                    page_number,
                    timestamp
                )
                VALUES (?, ?, ?)
            """, (
                document_id,
                page_number,
                datetime.now().isoformat()
            ))

            conn.commit()

        finally:
            conn.close()


    # ==================================================
    # GET UNIQUE PAGES VIEWED
    # ==================================================

    def get_unique_pages_viewed(self, document_id):

        conn = get_connection()

        try:

            cursor = conn.cursor()

            cursor.execute("""
                SELECT COUNT(DISTINCT page_number)
                FROM page_visits
                WHERE document_id = ?
            """, (document_id,))

            result = cursor.fetchone()[0]

            return result if result else 0

        finally:
            conn.close()


    # ==================================================
    # RESET ANALYTICS
    # ==================================================

    def reset_analytics(self):

        conn = get_connection()

        try:

            cursor = conn.cursor()

            cursor.execute("DELETE FROM page_visits")

            cursor.execute("DELETE FROM app_visits")

            conn.commit()

        finally:
            conn.close()
