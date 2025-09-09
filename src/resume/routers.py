from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session
from src.database import get_db
from src.users.dependencies import get_current_user
from src.resume.services_crud import get_resumes, create_resume
from src.resume.schemas import ResumeCreate, ResumeResponse
from src.users.models import User


router = APIRouter(prefix="/resumes", tags=["resumes"])


@router.get("/", response_model=list[ResumeResponse])
def read_resumes(skip: int = 0, limit: int = 100, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    resumes = get_resumes(db, user_id=current_user.id, skip=skip, limit=limit)
    return resumes


@router.post("/", response_model=ResumeResponse, status_code=status.HTTP_201_CREATED)
def create_new_resume(resume: ResumeCreate, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    return create_resume(db=db, resume=resume, user_id=current_user.id)
