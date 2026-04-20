from typing import Optional
from sqlmodel import Field, SQLModel
from datetime import datetime, timezone
from pydantic import EmailStr

class JobApplication(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    job_id: int = Field(foreign_key="job.id", index=True)
    applicant_name: str
    applicant_email: EmailStr
    resume_text: str
    status: str = Field(default="pending") # pending, reviewed, rejected, accepted
    applied_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))
