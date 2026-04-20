# Software Testing Project Report
**Career Opportunity Management Web Application**

## 1. Testing Strategy & Scope

The testing strategy for this application ensures high reliability and code quality across all layers of the stack. The scope includes four primary types of testing:

- **Unit Testing**: Focuses on isolated components like the `JobService`, abstracting away external dependencies.
- **Integration Testing**: Verifies that the application seamlessly interacts with the SQLite database via SQLModel.
- **REST API Testing**: Ensures all endpoints handle requests properly, respect data validation constraints, and return accurate HTTP status codes.
- **System (E2E) Testing**: Simulates real user interactions within a web browser to ensure the end-to-end journey functions as expected.

## 2. Tools & Frameworks Selection

The following tools were selected to fulfill the testing requirements:
- **Pytest**: Chosen for its simple syntax, powerful fixture system, and ecosystem. It serves as the test runner for all testing levels.
- **Pytest-Cov**: Used to measure code coverage to ensure the >85% threshold is consistently met.
- **FastAPI TestClient**: Based on `httpx`, it allows simulating HTTP requests to the API endpoints without starting a real server, ideal for fast REST API tests.
- **Unittest.mock (patch)**: Used for isolating business logic in unit tests (e.g., mocking the `send_confirmation_email` method to prevent actual email delivery during testing).
- **Playwright**: Selected for System/E2E testing because it supports modern browser automation, runs headless seamlessly in CI environments, and provides synchronous APIs that integrate easily with Pytest.

## 3. Test Implementation Details

### 3.1 Unit Tests (`tests/unit/test_services.py`)
- Tested the `JobService` methods isolated from actual database persistence by verifying return shapes and logic.
- Implemented `unittest.mock.patch` for the `send_confirmation_email` method to verify that applying for a job triggers the email logic accurately without sending real emails.

### 3.2 Integration Tests (`tests/integration/test_database.py`)
- Configured a temporary, in-memory SQLite database via the Pytest `conftest.py` file to prevent cross-contamination of test data.
- Verified that SQLAlchemy session commits accurately persist data to the schema and that data can be correctly queried.

### 3.3 REST API Tests (`tests/api/test_endpoints.py`)
- Validated POST/GET endpoints for both jobs and applications.
- Tested unhappy paths, such as attempting to apply for a non-existent job, ensuring the API responds with a `400 Bad Request` instead of a 500 server error.

### 3.4 System Tests (`tests/system/test_web.py`)
- Bootstrapped a live local Uvicorn server in a separate background thread during test execution.
- Used Playwright to launch a Chromium browser context.
- Scripted a complete user journey: Browsing the homepage -> Viewing a job detail page -> Filling out the application form -> Viewing the success confirmation page.

## 4. Challenges & Solutions

**Challenge**: Running Playwright alongside Pytest fixtures cleanly without blocking the main test thread.
**Solution**: Used a dedicated pytest fixture (`live_server`) that spins up the FastAPI app using Python's `threading` module, yielding the localhost URL for Playwright to target, and gracefully shutting it down during teardown.

**Challenge**: Mocking database sessions completely can often lead to brittle unit tests.
**Solution**: Since SQLite is fast and file-based, we opted to use a fast in-memory SQLite database for the "mocked" data persistence layer, but strictly mocked out *external* I/O like email sending. This strikes a balance between execution speed and reliable testing.

## 5. Testing Outcomes

- **Coverage**: The implemented suite achieves >85% coverage across the `app/` directory.
- **Robustness**: The application is resilient against bad inputs, gracefully responding with structured 400-level HTTP responses rather than crashing.
- **Automation**: The entire test suite, alongside Ruff linting, is orchestrated via GitHub Actions (`.github/workflows/ci.yml`), guaranteeing that tests pass on every push or pull request.
