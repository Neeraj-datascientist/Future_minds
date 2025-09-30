# Deployment Checklist

## Pre-deployment Checklist

- [ ] Ensure all environment variables are set in backend `.env` file
- [ ] Verify MongoDB connection details are correct
- [ ] Check that CORS origins are properly configured for production
- [ ] Confirm all dependencies are installed (both frontend and backend)

## Build Process

- [ ] Navigate to frontend directory
- [ ] Run build command: `npm run build` or `yarn build`
- [ ] Verify build was successful and files are in `frontend/build/` directory

## Server Configuration

- [ ] Ensure backend server is configured to serve static files from frontend build
- [ ] Verify API routes are working correctly
- [ ] Test that frontend is served at root path

## Testing

- [ ] Test application locally at `http://localhost:8000`
- [ ] Verify API endpoints work: `http://localhost:8000/api/`
- [ ] Check that all frontend components load correctly
- [ ] Test database connectivity

## Production Deployment

- [ ] Update environment variables for production
- [ ] Configure web server (nginx, Apache, etc.) if needed
- [ ] Set up SSL certificate if required
- [ ] Configure domain name and DNS settings
- [ ] Test production deployment thoroughly

## Common Issues and Solutions

### 404 Errors
- Ensure frontend has been built
- Verify build directory exists and contains [index.html](file:///c:/Users/Datamites/Desktop/futureminds-consultation/frontend/public/index.html)
- Check that backend is configured to serve static files

### API Connection Issues
- Verify MongoDB connection string
- Check CORS configuration
- Ensure backend server is running

### Frontend Not Loading
- Confirm build process completed successfully
- Check browser console for errors
- Verify static file serving configuration in backend