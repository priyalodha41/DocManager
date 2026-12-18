
import os
import pymupdf

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

THUMBNAIL_DIR = os.path.join(BASE_DIR, "storage", "thumbnails")


class ThumbnailGenerator:

    def __init__(self):
        self.total_page = 0

    def generate_thumbnail(self, pdf_path):

        os.makedirs(THUMBNAIL_DIR, exist_ok=True)

        doc = pymupdf.open(pdf_path)

        try:
            self.total_page = len(doc)

            if self.total_page == 0:
                raise ValueError("The uploaded PDF contains no pages.")

            page = doc.load_page(0)

            pix = page.get_pixmap()

            base_name = os.path.splitext(os.path.basename(pdf_path))[0] + ".png"

            thumb_path = os.path.join(THUMBNAIL_DIR, base_name)

            pix.save(thumb_path)

            return thumb_path

        finally:
            doc.close()
