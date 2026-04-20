from pydantic import BaseModel, EmailStr
from datetime import datetime

class JobApplicationBase(BaseModel):
    applicant_name: str
    applicant_email: EmailStr
    resume_text: str

class JobApplicationCreate(JobApplicationBase):
    job_id: int

class JobApplicationResponse(JobApplicationBase):
    id: int
    job_id: int
    status: str
    applied_at: datetime
    
    class Config:
        from_attributes = True
