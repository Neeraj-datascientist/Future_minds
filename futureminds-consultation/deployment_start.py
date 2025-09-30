#!/usr/bin/env python3
"""
Startup script for deployed version
"""

import os
import sys
from pathlib import Path

def start_server():
    """Start the server with proper paths for deployment"""
    # Add current directory to Python path
    current_dir = Path(__file__).parent.absolute()
    backend_dir = current_dir / "backend"
    
    if backend_dir.exists():
        sys.path.insert(0, str(backend_dir))
        os.chdir(backend_dir)
        
        # Import and run the server
        try:
            import uvicorn
            import server
            print("Starting FutureMinds Consultation Server...")
            uvicorn.run("server:app", host="0.0.0.0", port=int(os.environ.get("PORT", 8000)), reload=False)
        except Exception as e:
            print(f"Error starting server: {e}")
            print("Make sure all dependencies are installed:")
            print("pip install -r backend/requirements.txt")
    else:
        print("Backend directory not found. Please ensure the deployment structure is correct.")

if __name__ == "__main__":
    start_server()