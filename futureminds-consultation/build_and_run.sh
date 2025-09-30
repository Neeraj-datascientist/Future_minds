#!/bin/bash
echo "Building and running FutureMinds Consultation Platform"

echo ""
echo "Step 1: Building frontend..."
cd frontend
mkdir -p build
cp public/index.html build/index.html
echo "Frontend build completed."

echo ""
echo "Step 2: Starting backend server..."
cd ../backend
echo "Make sure to activate your Python virtual environment and install dependencies:"
echo "  python3 -m venv venv"
echo "  source venv/bin/activate"
echo "  pip install -r requirements.txt"
echo ""
echo "Then run:"
echo "  uvicorn server:app --reload"
echo ""
echo "The application will be available at http://localhost:8000"