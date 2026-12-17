
# 🗂️ Smart PDF Document Manager

A Python-based PDF Document Management System built with Streamlit. It allows users to upload, organize, search, read, and track PDF documents through an interactive web interface.

The application also includes an analytics dashboard to monitor application usage and document reading progress.

## 🚀 Features

### 1. PDF Upload & Management

- Upload PDF documents.
- Add custom tags for document organization.
- Add document descriptions.
- Associate lecture dates with uploaded documents.
- Generate and store PDF thumbnails.
- Manage document metadata through a database.

### 2. Smart Document Search

- Search documents using tags.
- Filter documents by lecture date.
- View document information and thumbnails.
- Open documents directly from search results.

### 3. PDF Reader Mode

- Read PDF documents page by page.
- Navigate using Previous and Next controls.
- Track individual page visits.
- Calculate document reading progress.
- Resume reading from the selected page during the active session.

### 4. Analytics Dashboard

- Track application usage and user interactions.
- Monitor upload and search activities.
- Track PDF page navigation.
- Calculate unique pages viewed.
- Visualize application usage through bar charts.
- Monitor reading progress for individual documents.

### 5. Admin Controls

- Password-protected database reset.
- Remove database records.
- Delete stored PDF files and generated thumbnails.
- Recreate storage directories after system reset.

## 🛠️ Tech Stack

| Technology    | Purpose                                   |
| ------------- | ----------------------------------------- |
| Python        | Core programming language                 |
| Streamlit     | Interactive web application               |
| SQLite        | Database management                       |
| Pandas        | Data analysis and manipulation            |
| python-dotenv | Environment variable management           |
| uv            | Python package and environment management |

## 📁 Project Structure

```text
Python_Project/
│
├── app/
│   └── main.py
│
├── core/
│   ├── analytics.py
│   ├── file_manager.py
│   ├── models.py
│   ├── reader.py
│   ├── services.py
│   └── thumbnail.py
│
├── db/
│   ├── database.py
│   └── repository.py
│
├── data/
│
├── storage/
│   ├── pdfs/
│   └── thumbnails/
│
├── .env
├── .gitignore
├── .python-version
├── instructions.txt
├── pyproject.toml
├── README.md
└── uv.lock
```

### Module Overview

**app/main.py**

- Main Streamlit application entry point.
- Integrates document management, search, reader mode, and analytics.
- Handles application navigation and session state.

**core/services.py**

- Handles document-related application services.
- Coordinates document operations.

**core/file_manager.py**

- Handles document file management.

**core/models.py**

- Defines application data models.

**core/reader.py**

- Handles PDF reading functionality.

**core/thumbnail.py**

- Handles PDF thumbnail generation.

**core/analytics.py**

- Records application events.
- Tracks document page visits.
- Calculates reading progress.
- Provides analytics data.

**db/database.py**

- Handles database initialization and configuration.

**db/repository.py**

- Handles database repository operations.

## ⚙️ Installation & Setup

### Prerequisites

- Python version specified in `.python-version`.
- uv package manager.

### 1. Clone the Repository

```bash
git clone <your-repository-url>
```

Navigate to the project directory:

```bash
cd Python_Project
```

### 2. Install Dependencies

Sync the project dependencies using uv:

```bash
uv sync
```

This creates the project environment and installs the dependencies defined in `pyproject.toml` and `uv.lock`.

### 3. Configure Environment Variables

Create a `.env` file in the root directory:

```env
ADMIN_PASSWORD=your_admin_password
```

Replace the placeholder with your preferred admin password.

**Note:** Never commit your `.env` file or sensitive credentials to GitHub.

### 4. Run the Application

Execute:

```bash
uv run streamlit run app/main.py
```

Streamlit will start the application and provide a local URL in your terminal.

Open that URL in your browser to access Smart PDF Document Manager.

## 📊 Application Workflow

1. Upload a PDF document.
2. Add tags, description, and lecture date.
3. Store the document and its associated information.
4. Search for documents using tags or dates.
5. Open a document in Reader Mode.
6. Navigate through PDF pages.
7. Track reading activity through the Analytics dashboard.

## 🔮 Future Improvements

- [ ] AI-powered PDF summarization.
- [ ] Semantic search using vector embeddings.
- [ ] Chat with PDF using Large Language Models (LLMs).
- [ ] Automatic document classification.
- [ ] User authentication and role-based access.
- [ ] Cloud-based document storage.
- [ ] Export analytics reports.
- [ ] Support for additional document formats.

## 🎯 Project Objective

The goal of Smart PDF Document Manager is to simplify document organization, retrieval, and reading progress tracking through a centralized application.

The project also provides a foundation for integrating AI-powered document intelligence features in the future.

---

**Built with Python, Streamlit, SQLite, and uv.**
