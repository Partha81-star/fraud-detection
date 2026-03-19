# 📋 Production Deployment Checklist

Use this checklist to ensure your application is production-ready before deployment.

## Pre-Deployment

### Code Quality
- [ ] All test scripts pass
- [ ] No debug print statements in production code
- [ ] Error handling is comprehensive
- [ ] Code follows PEP 8 standards
- [ ] Requirements.txt is up to date
- [ ] No hardcoded secrets or credentials

### Application Configuration
- [ ] SECRET_KEY is changed from default
- [ ] DEBUG mode is disabled
- [ ] Environment variables are documented
- [ ] .env.example is created and up to date
- [ ] FLASK_ENV is set to 'production'
- [ ] All relative paths work correctly

### Models & Data
- [ ] fraud_model.pkl is in models/ directory
- [ ] scaler.pkl is in models/ directory
- [ ] Training data is backed up (creditcard.csv)
- [ ] Model performance is documented
- [ ] Model update procedure is documented

### Documentation
- [ ] README.md is complete
- [ ] DEPLOYMENT_GUIDE.md is reviewed
- [ ] API documentation is clear
- [ ] Architecture is documented
- [ ] Troubleshooting guide exists

## Deployment Platform Setup

### Choose Your Platform
- [ ] Docker (Recommended for internship)
- [ ] Heroku (if free tier is acceptable)
- [ ] Azure App Service
- [ ] AWS (Elastic Beanstalk or EC2)
- [ ] Local server with systemd

### Create Deployment Files
- [ ] `wsgi.py` - WSGI entry point ✅
- [ ] `Dockerfile` - Docker configuration ✅
- [ ] `docker-compose.yml` - Docker Compose config ✅
- [ ] `Procfile` - Heroku deployment ✅
- [ ] `.dockerignore` - Docker build optimization ✅

### Install Required Tools
- [ ] (Docker) Docker Desktop
- [ ] (Heroku) Heroku CLI
- [ ] (Azure) Azure CLI
- [ ] (AWS) AWS CLI + EB CLI
- [ ] (Local) Gunicorn

## Pre-Launch Testing

### Local Testing
- [ ] Application runs without errors
- [ ] All endpoints respond correctly
- [ ] Sample data predictions work
- [ ] Health check endpoint works
- [ ] Static files load properly
- [ ] All HTML pages render

### API Testing
- [ ] POST /api/predict returns valid JSON
- [ ] GET /api/health returns healthy status
- [ ] Error responses are formatted correctly
- [ ] Request validation works
- [ ] Response times are acceptable

### Docker Testing (if using)
- [ ] Docker image builds successfully
- [ ] Container starts without errors
- [ ] Application is accessible from container
- [ ] Models load correctly
- [ ] Predictions work in container
- [ ] Container logs are readable

### Browser Testing
- [ ] UI loads and renders correctly
- [ ] Form inputs accept data
- [ ] Sample buttons populate data
- [ ] Arrow key navigation works
- [ ] Analyze button works and shows results
- [ ] Results display probabilities correctly
- [ ] Works on mobile devices (if needed)

## Security Checklist

### Secrets & Credentials
- [ ] No secrets in git history
- [ ] SECRET_KEY is securely random
- [ ] Database credentials use environment variables
- [ ] API keys are environment-based
- [ ] .env file is in .gitignore

### HTTP Security
- [ ] HTTPS/SSL enabled (on production domain)
- [ ] CORS is configured if needed
- [ ] Security headers are set
- [ ] Input validation is present
- [ ] SQL injection is prevented (N/A - no SQL DB)

### Access Control
- [ ] Rate limiting is configured
- [ ] Authentication added (if needed)
- [ ] Authorization checks are in place
- [ ] Admin endpoints are protected

## Performance & Monitoring

### Performance
- [ ] Response times are < 2 seconds
- [ ] Memory usage is acceptable
- [ ] CPU usage is under control
- [ ] Database queries are optimized (N/A)
- [ ] Caching is configured (if needed)

### Monitoring & Logging
- [ ] Application logging is enabled
- [ ] Log level is INFO or higher
- [ ] Error tracking is configured
- [ ] Health check endpoint exists
- [ ] Performance metrics are collected

### Database/Storage
- [ ] Backup strategy is documented
- [ ] Models directory is backed up
- [ ] Data directory is backed up
- [ ] Recovery procedure is documented

## Deployment

### Pre-Deployment
- [ ] All checklist items above are complete
- [ ] Team has reviewed changes
- [ ] Deployment plan is documented
- [ ] Rollback plan exists

### Initial Deployment
- [ ] Application deploys successfully
- [ ] All environment variables are set
- [ ] Models load correctly
- [ ] Application is accessible
- [ ] Health check passes

### Post-Deployment
- [ ] Monitor logs for errors
- [ ] Test all main features
- [ ] Performance is acceptable
- [ ] Team is notified
- [ ] Deployment documented

## Post-Deployment

### Monitoring (First Week)
- [ ] Check application logs daily
- [ ] Monitor error rates
- [ ] Monitor response times
- [ ] Monitor resource usage
- [ ] Collect user feedback

### Ongoing Maintenance
- [ ] Weekly backup verification
- [ ] Monthly security updates
- [ ] Quarterly performance review
- [ ] Annual disaster recovery drill

## Deployment Platforms Comparison

| Platform | Cost | Setup Time | Ease | Scalability |
|----------|------|-----------|------|-------------|
| Docker (Local) | FREE | 15 min | ⭐⭐ | Low |
| Heroku | FREE/Paid | 5 min | ⭐⭐⭐⭐⭐ | Medium |
| Azure App Service | Paid | 20 min | ⭐⭐⭐⭐ | High |
| AWS Elastic Beanstalk | Paid | 20 min | ⭐⭐⭐⭐ | High |
| AWS EC2 | Paid | 30 min | ⭐⭐⭐ | Very High |

## Recommended for Internship

### Option 1: Docker (Best Practice)
```bash
docker-compose up -d
# Access: http://localhost:5000
```
✅ Professional approach
✅ Industry standard
✅ Easy to show in portfolio
⏱️ 5 minutes to deploy

### Option 2: Heroku (Easy & Free)
```bash
heroku create your-app-name
git push heroku main
heroku open
```
✅ Free tier available
✅ Beginner-friendly
⚠️ Goes to sleep after 30 minutes
⏱️ 10 minutes to deploy

### Option 3: Local Gunicorn (Simplest)
```bash
pip install gunicorn
gunicorn wsgi:app
```
✅ Minimal setup
✅ Good for testing
❌ Not suitable for external access
⏱️ 2 minutes to deploy

## Helpful Commands

### Docker
```bash
# Start
docker-compose up -d

# View logs
docker-compose logs -f

# Stop
docker-compose down

# Rebuild
docker-compose up -d --build
```

### Heroku
```bash
# Deploy
git push heroku main

# View logs
heroku logs --tail

# Set variables
heroku config:set KEY=VALUE

# Restart
heroku restart
```

### Local Server
```bash
# Run
gunicorn -w 4 -b 0.0.0.0:5000 wsgi:app

# With auto-reload
gunicorn --reload wsgi:app
```

## Common Issues & Solutions

### "Port 5000 already in use"
```bash
# Kill existing process
lsof -i :5000 | grep LISTEN | awk '{print $2}' | xargs kill -9

# Or use different port
gunicorn -b 0.0.0.0:8000 wsgi:app
```

### "Models not found"
```bash
# Ensure models directory exists
mkdir -p models

# Ensure files are in correct location
ls -la models/
# Should show: fraud_model.pkl, scaler.pkl
```

### "Memory issues"
```bash
# Reduce Gunicorn workers
gunicorn -w 2 wsgi:app

# For Docker, increase memory
docker-compose config  # check memory limits
```

### "CORS errors"
```bash
# Add to app.py
from flask_cors import CORS
CORS(app)
```

## Next Steps After Deployment

1. ✅ Document the deployed URL
2. ✅ Create system monitoring
3. ✅ Set up automated backups
4. ✅ Plan scaling strategy
5. ✅ Schedule security audits
6. ✅ Plan model updates
7. ✅ Gather performance metrics

---

**Deployment Date:** ________________
**Platform:** ________________________
**URL:** _____________________________
**Status:** __________________________
**Notes:** ___________________________
