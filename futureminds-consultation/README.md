# FutureMinds Consultation Platform

A full-stack web application with a React frontend and FastAPI backend, ready for GitHub deployment.

## Project Structure
```
futureminds-consultation/
├── backend/              # FastAPI backend server
│   ├── server.py         # Main server application
│   ├── requirements.txt  # Python dependencies
│   └── ...
├── frontend/             # React frontend application
│   ├── public/           # Public assets
│   ├── src/              # Source code
│   ├── package.json      # Node.js dependencies
│   └── ...
├── .github/workflows/    # GitHub Actions workflows
└── README.md             # This file
```

## Prerequisites
- Python 3.8+
- Node.js 14+
- GitHub account

## Local Development

### Backend Setup
1. Navigate to the backend directory:
   ```bash
   cd backend
   ```

2. Create a virtual environment:
   ```bash
   python -m venv venv
   ```

3. Activate the virtual environment:
   - Windows: `venv\Scripts\activate`
   - macOS/Linux: `source venv/bin/activate`

4. Install Python dependencies:
   ```bash
   pip install -r requirements.txt
   ```

5. Run the backend server:
   ```bash
   python start_server.py
   ```

### Frontend Setup
1. Navigate to the frontend directory:
   ```bash
   cd frontend
   ```

2. Install Node.js dependencies:
   ```bash
   npm install
   ```

3. Start the development server:
   ```bash
   npm start
   ```

## GitHub Deployment

This repository is configured for automatic deployment to GitHub Pages using GitHub Actions.

### Automatic Deployment
1. Push changes to the `main` branch
2. GitHub Actions will automatically:
   - Build the React frontend
   - Package the FastAPI backend
   - Deploy to GitHub Pages

### Manual Deployment
1. Go to the "Actions" tab in your GitHub repository
2. Select the "Deploy to GitHub Pages" workflow
3. Click "Run workflow"

### Accessing Your Deployed Application
After deployment, your application will be available at:
`https://[your-username].github.io/futureminds-consultation/`

## API Endpoints
- `/api/` - Base path for all API endpoints
- `/api/status` - GET endpoint for status check

## Customization
To customize this application for your needs:

1. Update the frontend in the `frontend/src/` directory
2. Modify backend endpoints in `backend/server.py`
3. Add new dependencies to `frontend/package.json` or `backend/requirements.txt`
4. Update this README with your specific instructions

## Troubleshooting
If you encounter issues:
1. Check that all dependencies are properly listed in requirements files
2. Ensure the GitHub Actions workflow has proper permissions
3. Verify that the build process completes without errors