import pytest
from app.schemas.job import JobCreate
from app.schemas.application import JobApplicationCreate

def test_create_job(job_service):
    job_in = JobCreate(
        title="Software Engineer",
        description="A great job.",
        company="TechCorp",
        location="Remote"
    )
    job = job_service.create_job(job_in)
    assert job.id is not None
    assert job.title == "Software Engineer"
    assert job.is_active is True

def test_apply_for_job_success(job_service, mock_email_sender):
    # 1. Create a job first
    job = job_service.create_job(JobCreate(
        title="Data Scientist",
        description="Data role.",
        company="DataInc",
        location="NYC"
    ))
    
    # 2. Apply for the job
    app_in = JobApplicationCreate(
        job_id=job.id,
        applicant_name="Alice Smith",
        applicant_email="alice@example.com",
        resume_text="I am great at data."
    )
    application = job_service.apply_for_job(app_in)
    
    # 3. Verify application
    assert application.id is not None
    assert application.status == "pending"
    
    # 4. Verify email mock was called
    mock_email_sender.assert_called_once_with("alice@example.com", "Alice Smith", "Data Scientist")

def test_apply_for_nonexistent_job(job_service):
    app_in = JobApplicationCreate(
        job_id=999,
        applicant_name="Bob",
        applicant_email="bob@example.com",
        resume_text="Hire me."
    )
    with pytest.raises(ValueError, match="Job not found or not active"):
        job_service.apply_for_job(app_in)
