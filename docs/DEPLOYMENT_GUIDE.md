# 🚀 Deployment Guide: Fraud Detection System

This guide covers multiple deployment options for your fraud detection application.

## 📋 Table of Contents

1. [Local Deployment](#local-deployment)
2. [Docker Deployment](#docker-deployment)
3. [Heroku Deployment](#heroku-deployment)
4. [Azure App Service](#azure-app-service)
5. [AWS Deployment](#aws-deployment)
6. [Production Configuration](#production-configuration)

---

## Local Deployment

### Prerequisites
- Python 3.8+
- pip
- Virtual environment (recommended)

### Steps

1. **Create virtual environment**
   ```bash
   python -m venv venv
   source venv/Scripts/activate  # Windows
   # or
   source venv/bin/activate  # macOS/Linux
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Configure environment**
   ```bash
   cp .env.example .env
   # Edit .env and set SECRET_KEY to a secure random string
   ```

4. **Run development server**
   ```bash
   python app.py
   # Access at http://localhost:5000
   ```

### Production with Gunicorn (Local Server)

1. **Install production server**
   ```bash
   pip install gunicorn
   ```

2. **Run with Gunicorn**
   ```bash
   gunicorn -w 4 -b 0.0.0.0:5000 --timeout 120 wsgi:app
   ```

   - `-w 4`: Use 4 worker processes
   - `-b 0.0.0.0:5000`: Bind to all interfaces on port 5000
   - `--timeout 120`: 120 second timeout for long predictions

3. **Use with systemd (Linux)**
   
   Create file: `/etc/systemd/system/fraud-detection.service`
   ```ini
   [Unit]
   Description=Fraud Detection Service
   After=network.target

   [Service]
   User=www-data
   WorkingDirectory=/path/to/fraud-detection-system
   ExecStart=/path/to/venv/bin/gunicorn -w 4 -b 127.0.0.1:5000 wsgi:app
   Restart=always

   [Install]
   WantedBy=multi-user.target
   ```

   ```bash
   sudo systemctl start fraud-detection
   sudo systemctl enable fraud-detection
   ```

---

## Docker Deployment

### Prerequisites
- Docker installed
- Docker Compose (optional but recommended)

### Option 1: Docker Compose (Recommended)

1. **Build and run**
   ```bash
   docker-compose up -d
   ```

2. **Check logs**
   ```bash
   docker-compose logs -f web
   ```

3. **Stop container**
   ```bash
   docker-compose down
   ```

4. **Access application**
   - Open `http://localhost:5000`

### Option 2: Docker CLI

1. **Build image**
   ```bash
   docker build -t fraud-detection:latest .
   ```

2. **Run container**
   ```bash
   docker run -d \
     --name fraud-detection \
     -p 5000:5000 \
     -e FLASK_ENV=production \
     -e SECRET_KEY=your-secret-key \
     -v $(pwd)/models:/app/models \
     -v $(pwd)/data:/app/data \
     fraud-detection:latest
   ```

3. **View logs**
   ```bash
   docker logs -f fraud-detection
   ```

### Pushing to Registry

```bash
# Docker Hub
docker tag fraud-detection:latest yourusername/fraud-detection:latest
docker push yourusername/fraud-detection:latest

# Azure Container Registry
az acr build --registry myregistry --image fraud-detection:latest .

# AWS ECR
aws ecr get-login-password --region us-east-1 | docker login --username AWS --password-stdin 123456789.dkr.ecr.us-east-1.amazonaws.com
docker tag fraud-detection:latest 123456789.dkr.ecr.us-east-1.amazonaws.com/fraud-detection:latest
docker push 123456789.dkr.ecr.us-east-1.amazonaws.com/fraud-detection:latest
```

---

## Heroku Deployment

### Prerequisites
- Heroku CLI installed
- Heroku account (free tier available)
- Git installed

### Steps

1. **Initialize git (if not already done)**
   ```bash
   git init
   git add .
   git commit -m "Initial commit"
   ```

2. **Create Heroku app**
   ```bash
   heroku login
   heroku create your-app-name
   ```

3. **Set environment variables**
   ```bash
   heroku config:set SECRET_KEY=your-secret-key
   heroku config:set FLASK_ENV=production
   ```

4. **Deploy**
   ```bash
   git push heroku main  # or master depending on your branch name
   ```

5. **View logs**
   ```bash
   heroku logs --tail
   ```

6. **Open application**
   ```bash
   heroku open
   ```

### Free Tier Limitations
- App sleeps after 30 minutes of inactivity
- 550 free compute hours per month
- Limited to 512MB RAM

### Upgrade Free Tier
```bash
heroku dyno:type standard-1x
```

---

## Azure App Service Deployment

### Prerequisites
- Azure account
- Azure CLI installed

### Steps

1. **Create resource group**
   ```bash
   az group create \
     --name fraud-detection-rg \
     --location eastus
   ```

2. **Create App Service Plan**
   ```bash
   az appservice plan create \
     --name fraud-detection-plan \
     --resource-group fraud-detection-rg \
     --sku B1 \
     --is-linux
   ```

3. **Create Web App**
   ```bash
   az webapp create \
     --resource-group fraud-detection-rg \
     --plan fraud-detection-plan \
     --name your-app-name \
     --runtime "PYTHON:3.11"
   ```

4. **Deploy from local git**
   ```bash
   az webapp up \
     --resource-group fraud-detection-rg \
     --name your-app-name \
     --runtime "PYTHON:3.11"
   ```

5. **Configure environment variables**
   ```bash
   az webapp config appsettings set \
     --resource-group fraud-detection-rg \
     --name your-app-name \
     --settings \
       FLASK_ENV=production \
       SECRET_KEY=your-secret-key \
       SCM_DO_BUILD_DURING_DEPLOYMENT=true
   ```

6. **View logs**
   ```bash
   az webapp log tail \
     --resource-group fraud-detection-rg \
     --name your-app-name
   ```

### Using Docker on Azure
```bash
az webapp create \
  --resource-group fraud-detection-rg \
  --plan fraud-detection-plan \
  --name your-app-name \
  --deployment-container-image-name your-registry/fraud-detection:latest
```

---

## AWS Deployment

### Option 1: Elastic Beanstalk (Easiest)

1. **Install EB CLI**
   ```bash
   pip install awsebcli
   ```

2. **Initialize Elastic Beanstalk**
   ```bash
   eb init -p python-3.11 fraud-detection --region us-east-1
   ```

3. **Create environment**
   ```bash
   eb create fraud-detection-env
   ```

4. **Set environment variables**
   ```bash
   eb setenv SECRET_KEY=your-secret-key FLASK_ENV=production
   ```

5. **Deploy**
   ```bash
   eb deploy
   ```

6. **Open application**
   ```bash
   eb open
   ```

### Option 2: ECS/Fargate (Container-based)

1. **Create ECR repository**
   ```bash
   aws ecr create-repository --repository-name fraud-detection --region us-east-1
   ```

2. **Push Docker image**
   ```bash
   aws ecr get-login-password --region us-east-1 | docker login --username AWS --password-stdin 123456789.dkr.ecr.us-east-1.amazonaws.com
   docker build -t fraud-detection .
   docker tag fraud-detection:latest 123456789.dkr.ecr.us-east-1.amazonaws.com/fraud-detection:latest
   docker push 123456789.dkr.ecr.us-east-1.amazonaws.com/fraud-detection:latest
   ```

3. **Create Fargate task/service** (via AWS Console or CLI)

### Option 3: EC2 Instance

1. **Launch EC2 instance** (Ubuntu 20.04+)

2. **SSH into instance**
   ```bash
   ssh -i key.pem ubuntu@your-instance-ip
   ```

3. **Install dependencies**
   ```bash
   sudo apt update
   sudo apt install python3-pip python3-venv git nginx
   ```

4. **Clone repository**
   ```bash
   git clone your-repo-url
   cd fraud-detection-system
   ```

5. **Setup application**
   ```bash
   python3 -m venv venv
   source venv/bin/activate
   pip install -r requirements.txt
   pip install gunicorn
   ```

6. **Configure Nginx** (Create `/etc/nginx/sites-enabled/fraud-detection`)
   ```nginx
   server {
       listen 80;
       server_name _;

       location / {
           proxy_pass http://127.0.0.1:5000;
           proxy_set_header Host $host;
           proxy_set_header X-Real-IP $remote_addr;
       }
   }
   ```

7. **Create systemd service** (see Local Deployment section)

8. **Start services**
   ```bash
   sudo systemctl start nginx
   sudo systemctl start fraud-detection
   ```

---

## Production Configuration

### Security Checklist

- [ ] Change `SECRET_KEY` to a random secure string
- [ ] Set `DEBUG = False` in production configuration
- [ ] Use environment variables for sensitive data
- [ ] Enable HTTPS/SSL certificate
- [ ] Set strong password for any database access
- [ ] Configure CORS if needed
- [ ] Set up rate limiting
- [ ] Enable logging and monitoring
- [ ] Use a production WSGI server (Gunicorn, uWSGI, Waitress)
- [ ] Put behind a reverse proxy (Nginx, Apache)

### Environment Variables to Set

```bash
FLASK_ENV=production
SECRET_KEY=your-very-secure-random-string
FLASK_DEBUG=False
WORKERS=4  # Number of Gunicorn workers
TIMEOUT=120
```

### Monitoring and Logging

1. **Application Logging**
   ```python
   import logging
   logging.basicConfig(level=logging.INFO)
   ```

2. **Cloud Monitoring Solutions**
   - Heroku: Built-in logs
   - Azure: Application Insights
   - AWS: CloudWatch
   - Docker: Docker logs, ELK stack

3. **Health Check Endpoint**
   - Access `/api/health` to check application status
   - Returns: `{"status": "healthy", "model_loaded": true}`

### Database Backups

- Keep `/data/creditcard (1).csv` backed up
- Keep `/models/` directory backed up
- For production, consider database-backed feature stores

### Performance Optimization

1. **Gunicorn Workers**: Set to `2 × CPU_cores + 1`
   ```bash
   gunicorn -w 9 -b 0.0.0.0:5000 wsgi:app  # For 4-core server
   ```

2. **Caching**: Add response caching for API endpoints

3. **Load Balancing**: Use multiple instances behind a load balancer

---

## Troubleshooting

### Port Already in Use
```bash
# Find process using port 5000
lsof -i :5000  # macOS/Linux
netstat -ano | findstr :5000  # Windows

# Kill process
kill -9 PID  # macOS/Linux
taskkill /PID PID /F  # Windows
```

### Model Not Found
- Ensure `models/fraud_model.pkl` and `models/scaler.pkl` are present
- Check that MODEL_PATH environment variable is set correctly

### Permission Denied (Docker)
```bash
docker run --user root ...  # Run as root
# or
sudo usermod -aG docker $USER  # Add user to docker group
```

### Memory Issues
- Reduce Gunicorn workers: `-w 2`
- Increase container memory: `docker run -m 512m`
- Increase Heroku dyno size

---

## Next Steps

1. **Choose your deployment platform** based on:
   - Cost requirements
   - Scalability needs
   - Maintenance preferences

2. **Set up monitoring** for production health

3. **Configure backups** for models and data

4. **Test thoroughly** before going live

5. **Set up CI/CD pipeline** for automated deployments

---

## Additional Resources

- [Flask Deployment Options](https://flask.palletsprojects.com/en/2.3.x/deploying/)
- [Heroku Documentation](https://devcenter.heroku.com/)
- [Azure App Service Docs](https://docs.microsoft.com/en-us/azure/app-service/)
- [AWS Elastic Beanstalk](https://docs.aws.amazon.com/elasticbeanstalk/)
- [Docker Documentation](https://docs.docker.com/)
