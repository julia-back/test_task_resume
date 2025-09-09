from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from src.database import get_db
from src.users.dependencies import get_current_user
from src.external_ai.services import get_resume
from src.users.models import User


router = APIRouter(prefix="/ai", tags=["ai"])


@router.post("/resume/{resume_id}/improve")
def improve_resume(resume_id: int, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    resume = get_resume(db, resume_id=resume_id, user_id=current_user.id)
    if not resume:
        raise HTTPException(status_code=404, detail="Resume not found")
    improved_content = resume.content + " [Improved]"
    return {"original": resume.content, "improved": improved_content}
