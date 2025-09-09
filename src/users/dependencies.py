from fastapi import Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer
from sqlalchemy.orm import Session
from src.auth import utils
from src.users import models
from src.database import get_db


oauth2_scheme = OAuth2PasswordBearer(tokenUrl="token")


def get_current_user(token: str = Depends(oauth2_scheme), db: Session = Depends(get_db)):
    credentials_exception = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Could not validate credentials",
        headers={"WWW-Authenticate": "Bearer"},
    )

    email = utils.verify_token(token)
    if email is None:
        raise credentials_exception

    user = db.query(models.User).filter(email=models.User.email).first()
    if user is None:
        raise credentials_exception

    return user
