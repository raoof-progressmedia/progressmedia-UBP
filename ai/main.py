
from fastapi import FastAPI
from fastapi import APIRouter

app = FastAPI(title="Universal Boilerplate AI Service")

router = APIRouter(prefix="/ai")

@router.get("/health")
def health():
    return {"status": "ai service healthy"}

@router.get("/report")
def report():
    # placeholder: replace with real model inference
    return {"report": "sample report from ai service"}

app.include_router(router)

@app.get("/")
def root():
    return {"message": "AI service running. Use /ai/* routes."}
