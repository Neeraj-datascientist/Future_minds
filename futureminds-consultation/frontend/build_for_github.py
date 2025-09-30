#!/usr/bin/env python3
"""
Simple script to prepare frontend build for GitHub deployment
"""

import os
import shutil
from pathlib import Path

def build_frontend():
    """Create a simple build for GitHub Pages"""
    # Get the current directory
    current_dir = Path(__file__).parent.absolute()
    
    # Create build directory
    build_dir = current_dir / "build"
    if build_dir.exists():
        shutil.rmtree(build_dir)
    build_dir.mkdir()
    
    # Copy public files
    public_dir = current_dir / "public"
    if public_dir.exists():
        for item in public_dir.iterdir():
            if item.is_file():
                shutil.copy2(item, build_dir / item.name)
    
    print("Frontend build created successfully!")
    print(f"Build location: {build_dir}")

if __name__ == "__main__":
    build_frontend()