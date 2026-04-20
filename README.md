# Career Opportunity Management Web Application

A full-stack Python web application for posting, browsing, and applying for career opportunities. Built with FastAPI, SQLModel, Jinja2, and thoroughly tested with Pytest and Playwright.

## Prerequisites (Windows)
- Python 3.12+

## Setup & Installation

1. **Create and activate a virtual environment:**
   ```powershell
   py -3.12 -m venv .venv
   .\.venv\Scripts\activate
   ```

2. **Upgrade pip and install dependencies:**
   ```powershell
   python -m pip install --upgrade pip
   pip install -e ".[dev]"
   ```

3. **Install Playwright browsers (for end-to-end tests):**
   ```powershell
   playwright install
   ```

## Running the Application

To start the local development server:
```powershell
fastapi dev app/main.py
```
Or alternatively:
```powershell
uvicorn app.main:app --reload
```
The application will be accessible at:
- Web Interface: [http://127.0.0.1:8000](http://127.0.0.1:8000)
- REST API Documentation: [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs)

## Running the Test Suite

This project includes a comprehensive test suite (Unit, Integration, API, and System tests).

To run all tests with coverage:
```powershell
pytest
```

> **Note**: The Playwright system tests will launch a headless browser.

## Code Linting
To check the code quality with Ruff:
```powershell
ruff check .
```
