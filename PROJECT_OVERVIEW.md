# Project Overview for Beginners

Welcome to the Career Opportunity Management project! If you're new to web development, this document will help you understand how this application is built and how its pieces fit together.

## What is this application?
This is a web application where companies can post job opportunities, and users can browse and apply for those jobs.

## The Architecture (How it works)

This project uses a popular pattern in modern web development. It is split into different layers, each with a specific job:

1. **The Database (SQLite & SQLModel)**
   - **What it does:** Stores all the data (jobs and applications) permanently. We use SQLite because it saves everything in a simple file (`career_app.db`) on your computer, so you don't need a heavy database server to run it.
   - **Where to look:** `app/models/` and `app/core/database.py`

2. **The Business Logic (Services)**
   - **What it does:** This is the "brain" of the app. When someone applies for a job, this layer checks if the job actually exists, saves the application to the database, and simulates sending an email.
   - **Where to look:** `app/services/job_service.py`

3. **The User Interface (Jinja2 Templates & HTML/CSS)**
   - **What it does:** This is what the user sees in their browser. FastAPI takes our HTML files and injects dynamic data into them (like a list of jobs) before sending them to the user. We styled it using a modern dark-mode CSS theme.
   - **Where to look:** `app/templates/` and `app/static/style.css`

4. **The REST API (FastAPI)**
   - **What it does:** Think of the API as a waiter in a restaurant. It takes requests from external systems (or even our own automated tests), asks the "brain" (Service layer) to process them, and returns JSON data as a response.
   - **Where to look:** `app/api/endpoints.py`

## How Testing Works

In software development, we write code to test our code! This ensures that when we add new features, we don't accidentally break old ones. This project uses 4 types of tests:

- **Unit Tests:** Tests small, isolated pieces of code (like checking if the math is right).
- **Integration Tests:** Tests if the database can successfully save and load our data.
- **API Tests:** Pretends to be a user sending data over the internet and checks if the server responds correctly.
- **System (E2E) Tests:** Literally opens a hidden web browser (using Playwright), clicks buttons, types in text boxes, and checks if the website works from a real user's perspective.
