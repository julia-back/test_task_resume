from sqlalchemy import Column, String, Boolean, Integer
from src.database import Base


class User(Base):

    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    email = Column(String, unique=True, index=True)
    username = Column(String(100), nullable=True)
    password = Column(String)
    is_active = Column(Boolean, default=True)
