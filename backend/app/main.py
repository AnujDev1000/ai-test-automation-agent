from fastapi import FastAPI
from pathlib import Path
from fastapi.staticfiles import StaticFiles

from app.routes.test_routes import router
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(
    title="AI Test Automation Agent",
    description="AI-powered Playwright test generation platform",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/")
def home():
    return {
        "message": "AI Test Automation Agent is running"
    }


app.include_router(
    router,
    prefix="/api",
    tags=["Test Generation"]
)

SCREENSHOT_DIR = (
    Path(__file__).resolve().parents[1]
    / "reports"
    / "screenshots"
)

SCREENSHOT_DIR.mkdir(parents=True, exist_ok=True)

app.mount(
    "/screenshots",
    StaticFiles(directory=str(SCREENSHOT_DIR)),
    name="screenshots"
)