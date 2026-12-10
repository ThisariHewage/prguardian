
from fastapi import FastAPI, Depends
from sqlalchemy import text
from sqlalchemy.orm import Session

from app.database.connection import get_db

app = FastAPI(
    title="PRGuardian API",
    description="Autonomous Multi-Agent PR Review System",
    version="1.0.0"
)


@app.get("/")
async def root():
    return {
        "message": "Welcome to PRGuardian",
        "status": "running"
    }


@app.get("/health")
async def health():
    return {"status": "healthy"}


@app.get("/db-health")
def database_health(db: Session = Depends(get_db)):
    try:
        db.execute(text("SELECT 1"))

        return {
            "status": "healthy",
            "database": "PostgreSQL",
            "message": "Database connection successful"
        }

    except Exception:
        return {
            "status": "unhealthy",
            "database": "PostgreSQL",
            "message": "Database connection failed"
        }
