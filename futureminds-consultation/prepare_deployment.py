#!/usr/bin/env python3
"""
Script to prepare deployment package for GitHub Pages
"""

import os
import shutil
from pathlib import Path

def prepare_deployment():
    """Prepare deployment package"""
    # Get the current directory
    current_dir = Path(__file__).parent.absolute()
    
    # Create deployment directory
    deployment_dir = current_dir / "deployment"
    if deployment_dir.exists():
        shutil.rmtree(deployment_dir)
    deployment_dir.mkdir()
    
    # Copy backend
    backend_src = current_dir / "backend"
    backend_dst = deployment_dir / "backend"
    shutil.copytree(backend_src, backend_dst)
    
    # Copy frontend build if it exists
    frontend_build_src = current_dir / "frontend" / "build"
    if frontend_build_src.exists():
        frontend_dst = deployment_dir / "frontend"
        shutil.copytree(frontend_build_src, frontend_dst)
    
    # Copy README
    readme_src = current_dir / "README.md"
    readme_dst = deployment_dir / "README.md"
    if readme_src.exists():
        shutil.copy2(readme_src, readme_dst)
    
    print("Deployment package created successfully!")
    print(f"Package location: {deployment_dir}")

if __name__ == "__main__":
    prepare_deployment()