import os
import pymupdf

THUMBNAIL_DIR = os.path.join("storage", "thumbnails")

class ThumbnailGenerator:

    def __init__(self):
        self.total_page = 0

    def generate_thumbnail(self, pdf_path):
        doc = pymupdf.open(pdf_path)

        self.total_page = len(doc)

        page = doc.load_page(0)
        # low resolution
        pix = page.get_pixmap()

        base_name = os.path.basename(pdf_path).replace(".pdf", ".png")
        # c://hello/user/a/a.pdf
        # a.pdf
        # a.png
        thumb_path = os.path.join(THUMBNAIL_DIR, base_name)

        pix.save(thumb_path)

        doc.close()

        return thumb_path
