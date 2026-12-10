
from fastapi import FastAPI
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from datetime import datetime
from pathlib import Path

app = FastAPI(
    title="My Python Server",
    description="Simple FastAPI server",
    version="1.0.0"
)

BASE_DIR = Path(__file__).resolve().parent

# Static files
app.mount(
    "/static",
    StaticFiles(directory=BASE_DIR / "static"),
    name="static"
)


@app.get("/", response_class=HTMLResponse)
async def home():
    html_path = BASE_DIR / "static" / "index.html"
    return html_path.read_text(encoding="utf-8")


@app.get("/api")
async def get_info():
    return {
        "message": "Hello from FastAPI Server!",
        "status": "online",
        "time": datetime.now().isoformat()
    }


@app.get("/health")
async def health():
    return {
        "status": "healthy"
    }
