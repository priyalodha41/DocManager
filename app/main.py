
import streamlit as st
import os
import sys
import shutil
import pandas as pd

from dotenv import load_dotenv


# ==================================================
# STREAMLIT CONFIGURATION
# ==================================================

st.set_page_config(
    page_title="DocManager",
    page_icon="🗂️",
    layout="wide"
)


# ==================================================
# PROJECT PATH CONFIGURATION
# ==================================================

BASE_DIR = os.path.abspath(
    os.path.join(os.path.dirname(__file__), "..")
)

if BASE_DIR not in sys.path:
    sys.path.insert(0, BASE_DIR)


# ==================================================
# ENVIRONMENT VARIABLES AND SECRETS
# ==================================================

load_dotenv(os.path.join(BASE_DIR, ".env"))

# Streamlit Cloud: use st.secrets
# Local machine: use .env

try:
    ADMIN_PASSWORD = st.secrets["ADMIN_PASSWORD"]
except (KeyError, FileNotFoundError):
    ADMIN_PASSWORD = os.getenv("ADMIN_PASSWORD")


# ==================================================
# PROJECT IMPORTS
# ==================================================

from db.database import init_db, DB_PATH
from core.services import DocumentService
from core.analytics import AnalyticsService


# ==================================================
# DATABASE INITIALIZATION
# ==================================================

try:
    init_db()
except Exception as e:
    st.error("Database initialization failed.")
    st.exception(e)
    st.stop()


# ==================================================
# SESSION STATE INITIALIZATION
# ==================================================

if "search_result" not in st.session_state:
    st.session_state.search_result = []

if "selected_doc" not in st.session_state:
    st.session_state.selected_doc = None

if "current_page" not in st.session_state:
    st.session_state.current_page = 0

if "reader_mode" not in st.session_state:
    st.session_state.reader_mode = False

if "show_reset" not in st.session_state:
    st.session_state.show_reset = False


# ==================================================
# SERVICE INITIALIZATION
# ==================================================

analytics = AnalyticsService()
service = DocumentService()


# ==================================================
# APPLICATION HEADER
# ==================================================

st.title("🗂️ Smart PDF Document Manager")

st.divider()


# ==================================================
# ADMIN CONTROLS
# ==================================================

st.subheader("⚙️ Admin Controls")

if st.button("🧹 Clean Database"):
    st.session_state.show_reset = True


if st.session_state.show_reset:

    password_input = st.text_input(
        "Enter Admin Password",
        type="password"
    )

    if st.button("Confirm Reset"):

        if ADMIN_PASSWORD and password_input == ADMIN_PASSWORD:

            try:

                # Delete the SQLite database
                if os.path.exists(DB_PATH):
                    os.remove(DB_PATH)

                # Delete uploaded PDFs
                pdf_dir = os.path.join(
                    BASE_DIR,
                    "storage",
                    "pdfs"
                )

                # Delete thumbnails
                thumbnail_dir = os.path.join(
                    BASE_DIR,
                    "storage",
                    "thumbnails"
                )

                shutil.rmtree(
                    pdf_dir,
                    ignore_errors=True
                )

                shutil.rmtree(
                    thumbnail_dir,
                    ignore_errors=True
                )

                # Recreate storage directories
                os.makedirs(pdf_dir, exist_ok=True)
                os.makedirs(thumbnail_dir, exist_ok=True)

                # Reset session state
                st.session_state.search_result = []
                st.session_state.selected_doc = None
                st.session_state.current_page = 0
                st.session_state.reader_mode = False
                st.session_state.show_reset = False

                st.success("System reset successfully.")

                # Recreate database tables
                init_db()

                st.rerun()

            except Exception as e:
                st.error("System reset failed.")
                st.exception(e)

        else:
            st.error("Incorrect admin password.")


st.divider()


# ==================================================
# APPLICATION TABS
# ==================================================

tabs = st.tabs([
    "Upload",
    "Search & View",
    "Analytics"
])


# ==================================================
# TAB 1: UPLOAD PDF
# ==================================================

with tabs[0]:

    st.header("Upload PDF")

    uploaded_file = st.file_uploader(
        "Upload PDF",
        type=["pdf"]
    )

    tags = st.text_input(
        "Tags (comma separated)"
    )

    description = st.text_area(
        "Description"
    )

    lecture_date = st.date_input(
        "Lecture Date (optional)",
        value=None
    )

    if st.button("Upload"):

        if uploaded_file:

            try:

                analytics.record_app_visit("upload_click")

                service.upload_document(
                    uploaded_file,
                    tags,
                    description,
                    lecture_date
                )

                st.success("PDF uploaded successfully!")

            except Exception as e:
                st.error("PDF upload failed.")
                st.exception(e)

        else:
            st.error("Please upload a PDF file.")


# ==================================================
# TAB 2: SEARCH AND VIEW
# ==================================================

with tabs[1]:

    st.header("Search & View")

    col1, col2 = st.columns(2)

    with col1:
        search_tag = st.text_input(
            "Search by Tag"
        )

    with col2:
        search_date = st.date_input(
            "Search by Date",
            value=None
        )

    if st.button("Search"):

        try:

            analytics.record_app_visit("search_click")

            st.session_state.search_result = (
                service.search_document(
                    tag=search_tag if search_tag else None,
                    date=str(search_date) if search_date else None
                )
            )

        except Exception as e:
            st.error("Document search failed.")
            st.exception(e)


    results = st.session_state.search_result


    # --------------------------------------------------
    # SEARCH RESULTS
    # --------------------------------------------------

    if not st.session_state.reader_mode:

        if results:

            st.subheader(
                f"Results: {len(results)} documents"
            )

            container = st.container(height=500)

            with container:

                for doc in results:

                    col1, col2 = st.columns([1, 3])

                    with col1:

                        if doc.thumbnail_path and os.path.exists(
                            doc.thumbnail_path
                        ):

                            st.image(
                                doc.thumbnail_path,
                                width=120
                            )

                    with col2:

                        st.write(f"**{doc.name}**")

                        st.write(f"Tags: {doc.tags}")

                        st.write(
                            f"Description: {doc.description}"
                        )

                        st.write(
                            f"Lecture Date: {doc.lecture_date}"
                        )

                        if st.button(
                            "Open",
                            key=f"open_{doc.id}"
                        ):

                            st.session_state.selected_doc = doc

                            st.session_state.current_page = 0

                            st.session_state.reader_mode = True

                            st.rerun()

        else:

            st.info(
                "No documents found. Upload a document "
                "or adjust your search criteria."
            )


    # ==================================================
    # READER MODE
    # ==================================================

    if (
        st.session_state.reader_mode
        and st.session_state.selected_doc is not None
    ):

        st.divider()

        st.header("📖 Reader Mode Active")

        doc = st.session_state.selected_doc

        st.subheader(
            f"Reading: {doc.name}"
        )


        # --------------------------------------------------
        # PDF IMAGE DIRECTORY
        # --------------------------------------------------

        folder_name = os.path.splitext(
            os.path.basename(doc.path)
        )[0]

        image_dir = os.path.join(
            BASE_DIR,
            "storage",
            "pdfs",
            folder_name
        )


        # --------------------------------------------------
        # CHECK PDF IMAGES
        # --------------------------------------------------

        if not os.path.isdir(image_dir):

            st.error(
                "PDF page images not found. "
                "Please check whether PDF conversion was successful."
            )

        else:

            # Get available page images
            images = sorted(
                [
                    f for f in os.listdir(image_dir)
                    if f.lower().endswith(
                        (".png", ".jpg", ".jpeg")
                    )
                ]
            )

            if not images:

                st.error(
                    "No PDF page images found in the document folder."
                )

            else:

                # --------------------------------------------------
                # PAGE COUNT
                # --------------------------------------------------

                total_pages = len(images)

                if (
                    doc.total_pages is not None
                    and doc.total_pages != total_pages
                ):

                    st.warning(
                        f"Database reports {doc.total_pages} pages, "
                        f"but {total_pages} page images were found. "
                        "Showing the available pages."
                    )


                # --------------------------------------------------
                # CURRENT PAGE
                # --------------------------------------------------

                current_page = st.session_state.current_page

                current_page = max(
                    0,
                    min(current_page, total_pages - 1)
                )

                st.session_state.current_page = current_page


                # --------------------------------------------------
                # DISPLAY PDF PAGE
                # --------------------------------------------------

                img_path = os.path.join(
                    image_dir,
                    images[current_page]
                )

                st.image(
                    img_path,
                    width="stretch"
                )


                # --------------------------------------------------
                # PAGE NAVIGATION
                # --------------------------------------------------

                st.write(
                    f"Page {current_page + 1} of {total_pages}"
                )

                col1, col2, col3 = st.columns([1, 2, 1])

                with col1:

                    if st.button(
                        "⬅ Previous",
                        disabled=(current_page == 0)
                    ):

                        analytics.record_app_visit("prev_page")

                        st.session_state.current_page -= 1

                        st.rerun()


                with col3:

                    if st.button(
                        "Next ➡",
                        disabled=(current_page >= total_pages - 1)
                    ):

                        analytics.record_app_visit("next_page")

                        st.session_state.current_page += 1

                        st.rerun()


                # --------------------------------------------------
                # READING ANALYTICS
                # --------------------------------------------------

                analytics.record_page_visit(
                    doc.id,
                    current_page
                )

                unique_pages = analytics.get_unique_pages_viewed(
                    doc.id
                )

                progress = (
                    unique_pages / total_pages
                ) * 100 if total_pages else 0

                st.progress(
                    min(progress / 100, 1.0)
                )

                st.write(
                    f"Progress: {progress:.2f}% "
                    f"({unique_pages}/{total_pages})"
                )


        # --------------------------------------------------
        # CLOSE READER
        # --------------------------------------------------

        if st.button("Close Reader"):

            analytics.record_app_visit("close_reader")

            st.session_state.reader_mode = False

            st.session_state.selected_doc = None

            st.session_state.current_page = 0

            st.rerun()


# ==================================================
# TAB 3: ANALYTICS
# ==================================================

with tabs[2]:

    st.header("Analytics")


    # --------------------------------------------------
    # RESET ANALYTICS
    # --------------------------------------------------

    if st.button("Reset Analytics"):

        try:

            analytics.reset_analytics()

            st.success(
                "Analytics reset successfully."
            )

            st.rerun()

        except Exception as e:

            st.error("Unable to reset analytics.")

            st.exception(e)


    # --------------------------------------------------
    # APPLICATION USAGE
    # --------------------------------------------------

    st.subheader("App Usage")

    try:

        app_data = analytics.get_app_visits()

        df = pd.DataFrame(
            app_data,
            columns=["Event", "Count"]
        )

        if df.empty:

            st.info(
                "No analytics data yet. "
                "Perform some actions to see insights."
            )

        else:

            st.bar_chart(
                df.set_index("Event")
            )

    except Exception as e:

        st.error("Unable to load application analytics.")

        st.exception(e)


    # --------------------------------------------------
    # DOCUMENT READING PROGRESS
    # --------------------------------------------------

    st.subheader("Document Progress")

    try:

        docs = service.get_all_documents()

        data = []

        for doc in docs:

            unique_pages = analytics.get_unique_pages_viewed(
                doc.id
            )

            total_pages = doc.total_pages or 0

            progress = (
                unique_pages / total_pages
            ) * 100 if total_pages else 0

            data.append({

                "Document": doc.name,

                "Pages Read": unique_pages,

                "Total Pages": total_pages,

                "Progress (%)": round(progress, 2)

            })


        df_docs = pd.DataFrame(data)

        st.dataframe(
            df_docs,
            use_container_width=True
        )

    except Exception as e:

        st.error("Unable to load document progress.")

        st.exception(e)
