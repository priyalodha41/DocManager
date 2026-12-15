from core.file_manager import FileManager
from core.thumbnail import ThumbnailGenerator
from datetime import datetime


class DocumentService:
    
    def __init__(self):
        self.file_manager = FileManager()
        self.thumbnail_generator = ThumbnailGenerator()
    
    def upload_document(self, uploaded_file,tags,description,lecture_date=None):
        
        # 1. Save file
        file_path = self.file_manager.save_file(uploaded_file)
        
        # 2. Generate the thumbnail
        thumbnail_path = self.thumbnail_generator.generate_thumbnail(file_path)
        
        # 3. Total pages
        total_pages = self.thumbnail_generator.total_page