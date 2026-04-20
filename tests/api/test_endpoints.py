from fastapi.testclient import TestClient

def test_create_job_api(client: TestClient):
    response = client.post("/api/jobs/", json={
        "title": "API Tester",
        "description": "Test APIs all day.",
        "company": "Quality Assured",
        "location": "London"
    })
    assert response.status_code == 201
    data = response.json()
    assert data["title"] == "API Tester"
    assert "id" in data

def test_read_jobs_api(client: TestClient):
    client.post("/api/jobs/", json={
        "title": "API Tester 2",
        "description": "Test APIs all day.",
        "company": "Quality Assured",
        "location": "London"
    })
    
    response = client.get("/api/jobs/")
    assert response.status_code == 200
    data = response.json()
    assert len(data) >= 1

def test_apply_job_api(client: TestClient, mock_email_sender):
    # Create job
    job_resp = client.post("/api/jobs/", json={
        "title": "Apply API",
        "description": "Test applying.",
        "company": "Quality Assured",
        "location": "London"
    })
    job_id = job_resp.json()["id"]
    
    # Apply
    response = client.post("/api/applications/", json={
        "job_id": job_id,
        "applicant_name": "Charlie",
        "applicant_email": "charlie@example.com",
        "resume_text": "Hire me pls."
    })
    assert response.status_code == 201
    assert response.json()["status"] == "pending"

def test_apply_job_not_found_api(client: TestClient):
    response = client.post("/api/applications/", json={
        "job_id": 9999,
        "applicant_name": "Dave",
        "applicant_email": "dave@example.com",
        "resume_text": "Hire me pls."
    })
    assert response.status_code == 400
    assert response.json()["detail"] == "Job not found or not active"
