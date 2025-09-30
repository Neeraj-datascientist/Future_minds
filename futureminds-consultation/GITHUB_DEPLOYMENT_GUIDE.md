# GitHub Deployment Guide

This document explains how to deploy the FutureMinds Consultation Platform to GitHub Pages.

## Folder Structure

The repository is organized as follows:
```
futureminds-consultation/
├── backend/                  # FastAPI backend server
│   ├── server.py             # Main server application
│   ├── requirements.txt      # Python dependencies
│   └── start_server.py       # Local development startup script
├── frontend/                 # React frontend application
│   ├── public/               # Public assets
│   ├── src/                  # Source code
│   ├── package.json          # Node.js dependencies
│   └── build_for_github.py   # GitHub deployment build script
├── .github/workflows/        # GitHub Actions workflows
│   └── deploy.yml            # Deployment workflow
├── .gitignore                # Git ignore file
└── README.md                 # Project documentation
```

## Deployment Process

### 1. Create a New GitHub Repository
1. Go to GitHub and create a new repository
2. Name it `futureminds-consultation` (or any name you prefer)
3. Make sure it's public (required for GitHub Pages)

### 2. Upload the Folder
1. Copy the entire `futureminds-consultation` folder to your computer
2. Initialize git in the folder:
   ```bash
   cd futureminds-consultation
   git init
   git add .
   git commit -m "Initial commit"
   ```
3. Add your GitHub repository as remote:
   ```bash
   git remote add origin https://github.com/[your-username]/futureminds-consultation.git
   ```
4. Push to GitHub:
   ```bash
   git push -u origin main
   ```

### 3. Configure GitHub Pages
1. Go to your repository on GitHub
2. Click on "Settings" tab
3. Scroll down to "Pages" section
4. Under "Source", select:
   - Branch: `gh-pages`
   - Folder: `/ (root)`
5. Click "Save"

### 4. Trigger Deployment
The deployment will automatically start when you push to the `main` branch. You can also trigger it manually:

1. Go to the "Actions" tab in your repository
2. Select the "Deploy Full-Stack App" workflow
3. Click "Run workflow"

### 5. Access Your Application
After deployment (usually takes 1-2 minutes), your application will be available at:
`https://[your-username].github.io/futureminds-consultation/`

## Local Development

For local development, you can run:

### Backend:
```bash
cd backend
python start_server.py
```

### Frontend:
```bash
cd frontend
npm install
npm start
```

## Customization

To customize this application:

1. Modify frontend in `frontend/src/`
2. Update backend endpoints in `backend/server.py`
3. Add dependencies to `frontend/package.json` or `backend/requirements.txt`
4. Update documentation in `README.md`

## Troubleshooting

If deployment fails:

1. Check the Actions tab for error messages
2. Ensure all dependencies are properly listed
3. Verify the GitHub Pages settings are correct
4. Make sure the repository is public