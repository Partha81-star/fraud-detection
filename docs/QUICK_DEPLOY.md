# 🚀 Quick Deploy Guide (5-10 Minutes)

Choose one option below and follow the steps. All are tested and production-ready.

---

## Option 1: Docker (RECOMMENDED) ⭐⭐⭐⭐⭐

**Best for:** Portfolio, professional deployment, any environment

**Prerequisites:** Docker Desktop installed

### Quick Deploy
```bash
# 1. Navigate to project directory
cd c:\Users\parth\Desktop\internship

# 2. Start application (one command!)
docker-compose up -d

# 3. Wait 30 seconds for startup
# (Watch progress)

# 4. Open in browser
# http://localhost:5000

# 5. View logs if needed
docker-compose logs -f
```

### Stop
```bash
docker-compose down
```

### Rebuild (if needed)
```bash
docker-compose up -d --build
```

---

## Option 2: Heroku (EASIEST) ⭐⭐⭐⭐

**Best for:** Cloud hosting, free tier, easy sharing

**Prerequisites:** 
- Heroku account (free)
- Heroku CLI installed

### Quick Deploy
```bash
# 1. Login to Heroku
heroku login

# 2. Create app (choose unique name)
heroku create your-unique-app-name

# 3. Deploy from this folder
git push heroku main

# 4. It will give you a URL
# https://your-unique-app-name.herokuapp.com

# 5. View logs
heroku logs --tail
```

### Common Commands
```bash
# Set environment variables
heroku config:set SECRET_KEY=your-secret-key

# Open app
heroku open

# Scale dynos
heroku dyno:type standard-1x
```

**⚠️ Note:** Free tier sleeps after 30 mins of inactivity

---

## Option 3: Local Gunicorn Server ⭐⭐

**Best for:** Testing, local development, learning

**Prerequisites:** Python 3.8+, pip

### Quick Deploy
```bash
# 1. Navigate to project
cd c:\Users\parth\Desktop\internship

# 2. Install Gunicorn
pip install gunicorn

# 3. Run server
gunicorn -w 4 -b 0.0.0.0:5000 wsgi:app

# 4. Open browser
# http://localhost:5000

# 5. To stop
# Press Ctrl+C
```

---

## Option 4: Local Windows Service (ADVANCED)

**Best for:** Running on Windows server, automatic startup

### Setup
```bash
# 1. Install dependencies
pip install pywin32

# 2. Create service wrapper (advanced)
# See DEPLOYMENT_GUIDE.md for details
```

---

## Testing Your Deployment

After deployment, verify it's working:

```bash
# Test API health
curl http://localhost:5000/api/health

# Should return:
# {"model_loaded": true, "status": "healthy"}

# Open in browser
# http://localhost:5000

# Try "Load Fraud Sample" button
# Click "Analyze Transaction"
# Should show prediction
```

---

## Environment Variables (Optional)

If needed, create a `.env` file:

```env
FLASK_ENV=production
SECRET_KEY=your-very-secret-key-here-change-this
```

---

## Troubleshooting

### "Docker: command not found"
→ Install Docker Desktop: https://www.docker.com/products/docker-desktop

### "Port 5000 already in use"
→ Kill existing process or use different port:
```bash
# Different port with Gunicorn
gunicorn -b 0.0.0.0:8000 wsgi:app

# Different port with Docker
docker run -p 8000:5000 ...
```

### "Models not found"
→ Ensure `models/fraud_model.pkl` and `models/scaler.pkl` exist:
```bash
# Check
dir models/

# You should see:
# fraud_model.pkl
# scaler.pkl
```

### "Application won't start"
→ Check logs:
```bash
# Docker
docker-compose logs web

# Heroku
heroku logs --tail

# Gunicorn
# Check terminal output
```

---

## Deployment Checklist

Before going live, verify:

- [ ] Application starts without errors
- [ ] Can access http://localhost:5000
- [ ] Health check works: `/api/health`
- [ ] Sample buttons work
- [ ] Predictions display correctly
- [ ] No error messages in logs
- [ ] Environment variables are set (if needed)
- [ ] SECRET_KEY is changed from default

---

## Recommended Setup for Internship

**#1 Best Choice → Docker**
```bash
docker-compose up -d
# Professional, reproducible, shows best practices
```

**#2 Easy Choice → Heroku**
```bash
heroku create app-name && git push heroku main
# Cloud-hosted, externally accessible, free
```

**#3 Learning Choice → Gunicorn**
```bash
gunicorn wsgi:app
# Simple, good for understanding server behavior
```

---

## Going From Local to Production

### With Docker (Easiest)
```bash
# Local testing
docker-compose up

# Production deployment
# Same command works everywhere!
docker-compose up -d
```

### With Heroku
```bash
# Local testing
flask run

# Production deployment
git push heroku main
```

### With Custom Server
```bash
# Local testing
python app.py

# Production with Gunicorn
gunicorn wsgi:app

# Production with systemd
systemctl start fraud-detection
```

---

## Monitoring After Deployment

### Docker
```bash
# View logs
docker-compose logs -f web

# Check health
docker ps
# Should show your container running
```

### Heroku
```bash
# View logs
heroku logs --tail

# Check dyno
heroku ps
```

### Gunicorn
```bash
# Logs in terminal
# Use systemd for persistent logs:
journalctl -u fraud-detection -f
```

---

## Next Steps

1. ✅ Choose deployment option
2. ✅ Run the deploy command
3. ✅ Test the application
4. ✅ Share the URL (if cloud-hosted)
5. ✅ Monitor logs
6. ✅ Keep SECRET_KEY secure

---

## Need Help?

- **Full Guide:** See `docs/DEPLOYMENT_GUIDE.md`
- **Checklist:** See `docs/DEPLOYMENT_CHECKLIST.md`
- **Interactive Helper:** Run `python deploy.py`

---

**Good luck with your deployment! 🎉**
