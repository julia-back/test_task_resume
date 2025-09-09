from fastapi import FastAPI
from src.auth.routers import router as auth_router
from src.users.routers import router as users_router
from src.resume.routers import router as resume_router

app = FastAPI()

app.include_router(auth_router)
app.include_router(users_router)
app.include_router(resume_router)


@app.get("/")
def read_root():
    return {"message": "Auth API is running"}
