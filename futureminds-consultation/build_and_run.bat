@echo off
echo Building and running FutureMinds Consultation Platform

echo.
echo Step 1: Building frontend...
cd frontend
if not exist build mkdir build
copy public\index.html build\index.html >nul
echo Frontend build completed.

echo.
echo Step 2: Starting backend server...
cd ../backend
echo Make sure to activate your Python virtual environment and install dependencies:
echo   python -m venv venv
echo   venv\Scripts\activate
echo   pip install -r requirements.txt
echo.
echo Then run:
echo   uvicorn server:app --reload
echo.
echo The application will be available at http://localhost:8000
pause