
from contextlib import asynccontextmanager
from fastapi import FastAPI
from app.api.inquiries import router as inquiry_router
from app.database.database import initialize_database
from pathlib import Path
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles


# Initialize database when application starts
@asynccontextmanager
async def lifespan(app: FastAPI):

    initialize_database()

    yield


app = FastAPI(
    title="AI Business Process Automation Agent",
    description="An AI-powered business process automation platform",
    version="1.0.0",
    lifespan=lifespan
)

STATIC_DIR = Path(__file__).resolve().parent / "static"

app.mount(
    "/static",
    StaticFiles(directory=STATIC_DIR),
    name="static"
)

# Welcome endpoint
@app.get("/")
def root():
    return FileResponse(STATIC_DIR / "index.html")


# Health check endpoint
@app.get("/health")
def health_check():

    return {
        "status": "healthy",
        "application": "AI Business Process Automation Agent"
    }


# Register customer inquiry routes
app.include_router(inquiry_router)
