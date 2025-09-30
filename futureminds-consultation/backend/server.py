from fastapi import FastAPI, APIRouter
from fastapi.staticfiles import StaticFiles
from starlette.middleware.cors import CORSMiddleware
from starlette.responses import FileResponse
from starlette.exceptions import HTTPException as StarletteHTTPException
import os
import logging
from pathlib import Path


# Create the main app without a prefix
app = FastAPI(title="FutureMinds Consultation API")

# Create a router with the /api prefix
api_router = APIRouter(prefix="/api")

# Add your routes to the router instead of directly to app
@api_router.get("/")
async def root():
    return {"message": "FutureMinds Consultation API is running"}

@api_router.get("/status")
async def get_status():
    return {"status": "ok", "message": "Server is running"}

# Include the router in the main app
app.include_router(api_router)

# Serve frontend static files
# Check for build directory in current location (for GitHub Pages deployment)
frontend_build_path = Path(__file__).parent / "frontend"
if not frontend_build_path.exists():
    # Check for build directory in parent location (for local development)
    frontend_build_path = Path(__file__).parent.parent / "frontend" / "build"

if frontend_build_path.exists():
    # Serve static files
    app.mount("/static", StaticFiles(directory=frontend_build_path), name="static")
    
    # Serve the main index.html for any non-API routes
    @app.exception_handler(StarletteHTTPException)
    async def custom_http_exception_handler(request, exc):
        # If it's a 404 and not an API route, serve the frontend index.html
        if exc.status_code == 404 and not request.url.path.startswith("/api"):
            index_file = frontend_build_path / "index.html"
            if index_file.exists():
                return FileResponse(index_file)
        # Otherwise, return the default exception response
        return exc

    # Serve static files from root
    app.mount("/", StaticFiles(directory=frontend_build_path, html=True), name="frontend")

app.add_middleware(
    CORSMiddleware,
    allow_credentials=True,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)