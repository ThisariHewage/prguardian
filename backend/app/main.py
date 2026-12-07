from fastapi import FastAPI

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