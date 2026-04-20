from fastapi import APIRouter, Depends, HTTPException, status
from typing import List
from sqlmodel import Session
from app.core.database import get_session
from app.schemas.job import JobCreate, JobResponse
from app.schemas.application import JobApplicationCreate, JobApplicationResponse
from app.services.job_service import JobService

router = APIRouter()

def get_job_service(session: Session = Depends(get_session)):
    return JobService(session)

@router.post("/jobs/", response_model=JobResponse, status_code=status.HTTP_201_CREATED)
def create_job(job: JobCreate, service: JobService = Depends(get_job_service)):
    return service.create_job(job)

@router.get("/jobs/", response_model=List[JobResponse])
def read_jobs(skip: int = 0, limit: int = 100, service: JobService = Depends(get_job_service)):
    return service.get_jobs(skip=skip, limit=limit)

@router.get("/jobs/{job_id}", response_model=JobResponse)
def read_job(job_id: int, service: JobService = Depends(get_job_service)):
    job = service.get_job(job_id)
    if not job:
        raise HTTPException(status_code=404, detail="Job not found")
    return job

@router.post("/applications/", response_model=JobApplicationResponse, status_code=status.HTTP_201_CREATED)
def apply_for_job(application: JobApplicationCreate, service: JobService = Depends(get_job_service)):
    try:
        return service.apply_for_job(application)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
