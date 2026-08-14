from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.config import settings

app = FastAPI(
    title="DevVerse AI Lead Intelligence",
    description="Local-first lead intelligence application API",
    version="1.0.0"
)

# Configure CORS for the local frontend and any deployed frontend
allowed_origins = [o.strip() for o in settings.ALLOWED_ORIGINS.split(",") if o.strip()] or [
    "http://localhost:3000",
    "http://127.0.0.1:3000",
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=allowed_origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

from app.api.routes import leads
app.include_router(leads.router)

@app.get("/")
def read_root():
    return {"message": "Welcome to DevVerse AI Lead Intelligence API"}

@app.get("/health")
def health_check():
    return {"status": "ok"}
