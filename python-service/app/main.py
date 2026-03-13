from fastapi import FastAPI
from app.routers.briefings import router as briefing_router
from app.database import engine, Base
from app.models.briefing import Briefing
from app.api.receipts import router as receipts_router

Base.metadata.create_all(bind=engine)

app = FastAPI(title="AI Work Backend Test")

app.include_router(briefing_router)
app.include_router(receipts_router)

@app.get("/")
def health():
    return {"status": "ok"}