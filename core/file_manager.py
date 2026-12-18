
import os
from datetime import datetime

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

PDF_STORAGE = os.path.join(BASE_DIR, "storage", "pdfs")


class FileManager:

    def save_file(self, uploaded_file):

        # Create storage directory if it doesn't exist
        os.makedirs(PDF_STORAGE, exist_ok=True)

        # Generate unique filename
        timestamp = datetime.now().strftime("%Y%m%d%H%M%S")

        filename = f"{timestamp}_{os.path.basename(uploaded_file.name)}"

        file_path = os.path.join(PDF_STORAGE, filename)

        # Save file
        with open(file_path, "wb") as f:
            f.write(uploaded_file.getbuffer())

        return file_path
