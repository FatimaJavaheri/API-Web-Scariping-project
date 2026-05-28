# FastAPI-Streamlit-News-App
This is a project which scrap into an HTML file and find some news then you can see that news by clicking on a button in a website created by Stremlit and is connected to an API.
# 📰 News App

A simple full-stack news application built with **FastAPI**, **SQLAlchemy**, **BeautifulSoup4**, and **Streamlit**. The app scrapes news data from a local HTML file, stores it in a database, and displays the saved records in a web UI.

---

## Overview

This project is composed of two main parts:

- **Backend (`main.py`)**: A FastAPI service that parses news articles from `news.html`, saves them to a database, and returns all stored news items.
- **Frontend (`frontend.py`)**: A Streamlit interface that lets the user trigger data import and view all saved news.

---

## Features

- Scrape news items from a local HTML source
- Save unique news records to a database
- Prevent duplicate inserts by checking the news title
- Display all stored news in a Streamlit UI
- Simple API-based communication between frontend and backend

---

## Tech Stack

- **Python**
- **FastAPI**
- **Streamlit**
- **SQLAlchemy**
- **BeautifulSoup4**
- **Requests**
- **Pydantic**
- **HTML parsing**

---

## Project Structure
```text
.
├── database.py        # Database connection and session configuration
├── frontend.py        # Streamlit frontend UI
├── main.py            # FastAPI backend, scraping, and API routes
├── models.py          # SQLAlchemy ORM models
├── news.html          # Local HTML source containing news articles
├── pic.png            # Image asset used in the frontend
├── requirements.txt   # Python dependencies
└── schemas.py         # Pydantic schemas for request/response validation
```
---

## How It Works

### 1) Scraping News Data
The backend reads `news.html` and parses article blocks such as:

- `h2.title`
- `p.date`
- `p.topic`
- `p.summary`

Each article is converted into a structured news item using the schema definitions.

### 2) Saving to Database
When the user triggers the import action, the backend:

- loads the scraped news
- checks whether each title already exists
- inserts only new items into the database
- returns a summary of inserted vs skipped records

### 3) Showing Saved News
The frontend sends a request to the backend to fetch all stored records and displays the results in the Streamlit interface.

---

## API Endpoints

### `GET /post_to_sql`
Scrapes news from `news.html` and stores new records in the database.

**Example response:**
```json
{
  "message": "News processed successfully",
  "inserted": 5,
  "skipped": 2
}
```

### `GET /show_all_news`
Returns all stored news items from the database.

**Response:**
```json
[
  {
    "title": "Sample News",
    "date": "2025-01-01",
    "topic": "Technology",
    "summary": "This is a sample summary."
  }
]
```

---

## Installation

Clone the repository and install dependencies:

```bash
git clone https://github.com/FatimaJavaheri/FastAPI-Streamlit-News-App.git
cd FastAPI-Streamlit-News-App
pip install -r requirements.txt
```
---

## Running the Project

### 1) Start the FastAPI backend
```bash
uvicorn main:app --reload
```

### 2) Start the Streamlit frontend
Open another terminal and run:

```bash
streamlit run frontend.py
```

---

## File Roles

- **`main.py`**: Contains FastAPI app setup, scraping logic, and API endpoints
- **`frontend.py`**: Builds the user interface and connects to backend endpoints
- **`database.py`**: Configures SQLAlchemy engine and database sessions
- **`models.py`**: Defines the `News` database model
- **`schemas.py`**: Defines Pydantic models like `NewsItem`
- **`requirements.txt`**: Lists all required Python packages
- **`news.html`**: Source file used for extracting article data
- **`pic.png`**: Frontend image/logo asset

---

## Notes

- Duplicate records are filtered based on the news title.
- The backend uses a local HTML file instead of a live website.
- The frontend should point to the correct backend URL.
- If `frontend.py` uses `https://localhost:8000` and your backend is not configured for HTTPS, change it to:

```python
API_BASE = "http://localhost:8000"
```

---

## Future Improvements

- Change `/post_to_sql` from `GET` to `POST`
- Add database migration support with Alembic
- Improve Streamlit UI design
- Add search and filtering for news items
- Support real-time scraping from external sources
- Add logging and test coverage

---

## License

This project is available under the MIT License.
