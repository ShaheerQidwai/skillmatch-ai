from fastapi import HTTPException
from fastapi import FastAPI, UploadFile, File, Depends
from fastapi.responses import JSONResponse
from core.config import setup_cors
import os
from sqlalchemy.orm import Session
from db import get_db
from models import Resume
from schemas import ResumeOut

app = FastAPI(title="SkillMatch AI")
setup_cors(app)

# Create folder to save uploaded files
UPLOAD_DIR = "uploads"
os.makedirs(UPLOAD_DIR, exist_ok=True)

@app.post("/upload-resume", response_model=ResumeOut)
async def upload_resume(
    file: UploadFile = File(...),
    db: Session = Depends(get_db),
    user_id: int = 1
):
    file_path = os.path.join(UPLOAD_DIR, file.filename)

    with open(file_path, "wb") as f:
        f.write(await file.read())

    resume = Resume(
        filename=file.filename,
        filepath=file_path,
        user_id=user_id
    )

    db.add(resume)
    db.commit()
    db.refresh(resume)

    return resume


    
@app.get("/")
def root():
    return {"message": "SkillMatch AI backend is running"}

@app.get("/health")
def health_check():
    return {"status": "ok"}


# from db import engine, Base
# from models import User, Resume

# Base.metadata.create_all(bind=engine)
