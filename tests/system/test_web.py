import pytest
import threading
import time
import uvicorn
from playwright.sync_api import sync_playwright
from app.main import app

# Spin up a real server for playwright tests
@pytest.fixture(scope="module")
def live_server():
    # Setup test DB (we use an in memory sqlite for simplicity or a file)
    # To not interfere with the dev DB, let's just use the app as is (with SQLite)
    # In a real project, we'd configure a test-specific DB via env vars
    server = uvicorn.Server(uvicorn.Config(app, host="127.0.0.1", port=8001, log_level="critical"))
    thread = threading.Thread(target=server.run)
    thread.daemon = True
    thread.start()
    
    # Wait for server to start
    time.sleep(2)
    yield "http://127.0.0.1:8001"
    
    # Teardown
    server.should_exit = True
    thread.join(timeout=2)

def test_system_e2e_journey(live_server, mock_email_sender):
    from playwright.sync_api import sync_playwright, expect
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()
        
        # 1. First, create a job via API so it shows on the UI
        api_request = browser.new_context().request
        resp = api_request.post(f"{live_server}/api/jobs/", data={
            "title": "Playwright Engineer",
            "description": "E2E testing is fun.",
            "company": "E2E Corp",
            "location": "Browser"
        })
        assert resp.status == 201
        
        # 2. Go to home page
        page.goto(f"{live_server}/")
        page.wait_for_load_state("networkidle")
        
        # 3. Expect title
        expect(page).to_have_title("Career Opportunities")
        
        # 4. Click on the job link
        page.click("text=Playwright Engineer")
        
        # 5. Expect job details
        page.wait_for_selector("text=E2E Corp")
        
        # 6. Click apply
        page.click("text=Apply for this Position")
        
        # 7. Fill out form
        page.fill("#applicant_name", "E2E User")
        page.fill("#applicant_email", "e2e@example.com")
        page.fill("#resume_text", "My playwright script.")
        
        # 8. Submit form
        page.click("button[type=submit]")
        
        # 9. Verify success
        page.wait_for_selector("text=We have received your application")
        
        browser.close()
