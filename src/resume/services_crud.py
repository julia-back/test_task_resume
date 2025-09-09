from sqlalchemy.orm import Session
from src.resume.models import Resume
from src.resume import schemas


def get_resumes(db: Session, user_id: int, skip: int = 0, limit: int = 100):
    return db.query(Resume).filter(Resume.owner_id == user_id).offset(skip).limit(limit).all()


def create_resume(db: Session, resume: schemas.ResumeCreate, user_id: int):
    db_resume = Resume(**resume.dict(), owner_id=user_id)
    db.add(db_resume)
    db.commit()
    db.refresh(db_resume)
    return db_resume
