
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy import text
from sqlalchemy.orm import Session

from app.database import get_db

router = APIRouter(
    prefix="/api/health",
    tags=["health"],
)


@router.get("")
def health_check():
    return {
        "status": "ok",
        "message": "HerHealth API is running",
    }


@router.get("/ready")
def readiness_check(db: Session = Depends(get_db)):
    try:
        db.execute(text("SELECT 1"))
        return {
            "status": "ready",
            "api": "running",
            "database": "connected",
        }
    except Exception:
        raise HTTPException(
            status_code=503,
            detail={
                "status": "not ready",
                "message": "Database connection failed",
            },
        )
