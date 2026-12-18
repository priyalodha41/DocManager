
import os
import pymupdf

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

PDF_STORAGE = os.path.join(BASE_DIR, "storage", "pdfs")


class PDFReader:

    def convert_pdf_to_images(self, pdf_path):

        folder_name = os.path.splitext(os.path.basename(pdf_path))[0]

        output_dir = os.path.join(PDF_STORAGE, folder_name)

        os.makedirs(output_dir, exist_ok=True)

        doc = pymupdf.open(pdf_path)

        image_paths = []

        try:
            for i in range(len(doc)):

                page = doc.load_page(i)

                matrix = pymupdf.Matrix(2, 2)

                pix = page.get_pixmap(matrix=matrix)

                img_path = os.path.join(output_dir, f"page_{i}.png")

                pix.save(img_path)

                image_paths.append(img_path)

            return image_paths

        finally:
            doc.close()
