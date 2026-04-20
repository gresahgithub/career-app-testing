from typing import List, Optional
from sqlmodel import Session, select
from app.models.job import Job
from app.schemas.job import JobCreate
from app.models.application import JobApplication
from app.schemas.application import JobApplicationCreate

class JobService:
    def __init__(self, session: Session):
        self.session = session

    def create_job(self, job_create: JobCreate) -> Job:
        db_job = Job.model_validate(job_create)
        self.session.add(db_job)
        self.session.commit()
        self.session.refresh(db_job)
        return db_job

    def get_jobs(self, skip: int = 0, limit: int = 100) -> List[Job]:
        statement = select(Job).offset(skip).limit(limit)
        results = self.session.exec(statement)
        return results.all()

    def get_job(self, job_id: int) -> Optional[Job]:
        return self.session.get(Job, job_id)

    def apply_for_job(self, application_create: JobApplicationCreate) -> JobApplication:
        job = self.get_job(application_create.job_id)
        if not job or not job.is_active:
            raise ValueError("Job not found or not active")
        
        db_application = JobApplication.model_validate(application_create)
        self.session.add(db_application)
        self.session.commit()
        self.session.refresh(db_application)
        
        self.send_confirmation_email(db_application.applicant_email, db_application.applicant_name, job.title)
        
        return db_application

    def send_confirmation_email(self, email: str, name: str, job_title: str):
        """
        Simulates sending an email. This is meant to be mocked in unit tests.
        """
        # In a real app we'd connect to an SMTP server here
        # E.g. server = smtplib.SMTP('localhost') ... server.sendmail(...)
        pass
