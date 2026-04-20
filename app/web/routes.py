from fastapi import APIRouter, Request, Depends, Form, HTTPException
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
from sqlmodel import Session
from app.core.database import get_session
from app.services.job_service import JobService
from app.schemas.application import JobApplicationCreate
import os

router = APIRouter()
templates_dir = os.path.join(os.path.dirname(os.path.dirname(__file__)), "templates")
templates = Jinja2Templates(directory=templates_dir)

def get_job_service(session: Session = Depends(get_session)):
    return JobService(session)

@router.get("/", response_class=HTMLResponse)
def home(request: Request, service: JobService = Depends(get_job_service)):
    jobs = service.get_jobs()
    return templates.TemplateResponse(request=request, name="index.html", context={"jobs": jobs})

@router.get("/jobs/{job_id}", response_class=HTMLResponse)
def job_detail(request: Request, job_id: int, service: JobService = Depends(get_job_service)):
    job = service.get_job(job_id)
    if not job:
        raise HTTPException(status_code=404, detail="Job not found")
    return templates.TemplateResponse(request=request, name="job_detail.html", context={"job": job})

@router.get("/apply/{job_id}", response_class=HTMLResponse)
def apply_page(request: Request, job_id: int, service: JobService = Depends(get_job_service)):
    job = service.get_job(job_id)
    if not job:
        raise HTTPException(status_code=404, detail="Job not found")
    return templates.TemplateResponse(request=request, name="apply.html", context={"job": job})

@router.post("/apply/{job_id}", response_class=HTMLResponse)
def submit_application(
    request: Request, 
    job_id: int, 
    applicant_name: str = Form(...),
    applicant_email: str = Form(...),
    resume_text: str = Form(...),
    service: JobService = Depends(get_job_service)
):
    try:
        application_data = JobApplicationCreate(
            job_id=job_id,
            applicant_name=applicant_name,
            applicant_email=applicant_email,
            resume_text=resume_text
        )
        service.apply_for_job(application_data)
        # For simplicity, we just return a success page or redirect to home with success
        return templates.TemplateResponse(request=request, name="success.html", context={"message": "Application submitted successfully!"})
    except Exception as e:
        job = service.get_job(job_id)
        return templates.TemplateResponse(request=request, name="apply.html", context={"job": job, "error": str(e)})
