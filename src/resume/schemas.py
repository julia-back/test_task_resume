from pydantic import BaseModel


class ResumeBase(BaseModel):
    title: str
    content: str


class ResumeCreate(ResumeBase):
    pass


class ResumeResponse(ResumeBase):
    id: int
    owner_id: int

    class Config:
        from_attributes = True
