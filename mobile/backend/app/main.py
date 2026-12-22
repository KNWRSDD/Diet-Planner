"""
Main FastAPI application for Mobile backend.
Independent implementation from Web backend but follows identical API contracts.
"""

from fastapi import FastAPI, Depends, HTTPException, status, Request
from fastapi.responses import JSONResponse
from fastapi.middleware.cors import CORSMiddleware
from fastapi.middleware.rate_limiting import RateLimitMiddleware
import logging
import time
from datetime import datetime

from .db.session import engine, Base
from .models import user, trainer_client
from .api.v1 import auth, users, nutrition, foods, diet, tracking, recipes, notifications, admin

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

# Create FastAPI application
app = FastAPI(
    title="Diet Planner Mobile API",
    version="1.0.0",
    description="Mobile backend for Diet Planner & Trainer Management Platform",
    openapi_url="/api/v1/openapi.json",
    docs_url="/api/v1/docs",
    redoc_url="/api/v1/redoc",
)

# Create database tables
@app.on_event("startup")
async def startup_event():
    """Initialize database and services on startup."""
    logger.info("Starting Mobile Backend...")

    # Create tables if they don't exist
    Base.metadata.create_all(bind=engine)
    logger.info("Database tables created/verified")


# Health check endpoint
@app.get("/api/v1/health", include_in_schema=False)
async def health_check():
    """Health check endpoint for monitoring."""
    return {
        "status": "healthy",
        "timestamp": datetime.utcnow().isoformat(),
        "version": "1.0.0"
    }


# Create database tables
Base.metadata.create_all(bind=engine)

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Configure properly in production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# Include routers
app.include_router(auth.router, prefix="/api/v1", tags=["auth"])
app.include_router(users.router, prefix="/api/v1", tags=["users"])
app.include_router(nutrition.router, prefix="/api/v1", tags=["nutrition"])
app.include_router(foods.router, prefix="/api/v1", tags=["foods"])
app.include_router(diet.router, prefix="/api/v1", tags=["diet-planning"])
app.include_router(tracking.router, prefix="/api/v1", tags=["tracking"])
app.include_router(recipes.router, prefix="/api/v1", tags=["recipes"])
app.include_router(notifications.router, prefix="/api/v1", tags=["notifications"])
app.include_router(admin.router, prefix="/api/v1", tags=["admin"])


if __name__ == "__main__":
    import uvicorn
    uvicorn.run("app.main:app", host="0.0.0.0", port=8001, reload=True)