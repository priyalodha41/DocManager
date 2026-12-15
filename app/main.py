import streamlit as st
import os
import sys

# os.path.dirname(__file__) # app
# os.path.join(os.path.dirname(__file__), "..") # parent dir -> Python_Project
# base_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
# sys.path.append(base_dir)

BASE_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
sys.path.append(BASE_DIR)
from db.database import init_db

from core.services import DocumentService

service = DocumentService()

st.set_page_config(page_title="DocManager", page_icon="📄", layout="wide")

st.title("Welcome to DocManager")

st.divider()

init_db()  # Initialize the database if it doesn't exist

tabs=st.tabs(["Upload Document", "Search & View Documents", "Analytics & Insights"])

with tabs[0]:
    st.header("Upload PDF")
    uploaded_file = st.file_uploader("Upload PDF", type=["pdf"])
    tags = st.text_input("Tags (comma separated)")
    description = st.text_area("Description")
    lecture_date = st.date_input("Lecture Date (optional)", value=None)

    if st.button("Upload"):

        if uploaded_file:
            service.upload_document(uploaded_file, tags, description, lecture_date)
        else :
            st.error("Please upload a file")

with tabs[1]:
    pass  # Placeholder for the Search & View Documents tab content

with tabs[2]:
    pass  # Placeholder for the Analytics & Insights tab content