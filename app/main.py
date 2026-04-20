from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from app.core.database import create_db_and_tables
from app.api.endpoints import router as api_router
from app.web.routes import router as web_router
import os

app = FastAPI(title="Career Opportunity Management")

# Mount static files
static_dir = os.path.join(os.path.dirname(__file__), "static")
os.makedirs(static_dir, exist_ok=True)
app.mount("/static", StaticFiles(directory=static_dir), name="static")

# Include Routers
app.include_router(api_router, prefix="/api", tags=["api"])
app.include_router(web_router, tags=["web"])

@app.on_event("startup")
def on_startup():
    create_db_and_tables()
