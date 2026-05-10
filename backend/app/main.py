# main.py
from fastapi import FastAPI
from .app.api.routes import router as complaint_router

app = FastAPI(title="Apartment Management API", version="1.0.0")

app.include_router(complaint_router)

# You can add startup/shutdown events, middleware, etc.
