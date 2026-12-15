
from fastapi import APIRouter

router = APIRouter(
    prefix="/print-jobs",
    tags=["Print Jobs"]
)


@router.get("/")
def get_print_jobs():
    return {
        "message": "Print Jobs API is working"
    }


@router.get("/{job_id}")
def get_print_job(job_id: int):
    return {
        "message": "Print Job details",
        "job_id": job_id
    }
  
