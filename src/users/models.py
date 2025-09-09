from sqlalchemy import Column, String, Boolean
import uuid
from src.database import Base


class User(Base):

    __tablename__ = "users"

    uuid = Column(String(36), primary_key=True, default=lambda: uuid.uuid4())
    email = Column(String(50), unique=True, nullable=False)
    password = Column(String, nullable=False)
    username = Column(String(100), unique=True, nullable=True)
    is_active = Column(Boolean, default=True)
