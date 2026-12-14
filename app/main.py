import streamlit as st
import os
import sys

# os.path.dirname(__file__) # app
# os.path.join(os.path.dirname(__file__), "..") # parent dir -> DocManager
# base_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
# sys.path.append(base_dir)

BASE_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
sys.path.append(BASE_DIR)
from db.database import init_db


st.set_page_config(page_title="DocManager", page_icon="📄", layout="wide")

st.title("Welcome to DocManager")

st.divider()

init_db()  # Initialize the database if it doesn't exist

tabs=st.tabs(["Upload Document", "Search & View Documents", "Analytics & Insights"])

with tabs[0]:
    pass  # Placeholder for the Upload Document tab content

with tabs[1]:
    pass  # Placeholder for the Search & View Documents tab content

with tabs[2]:
    pass  # Placeholder for the Analytics & Insights tab content