# 🚀 AWS Deployment Guide: Fraud Detection System

Complete guide to deploy the fraud detection system on AWS using Elastic Beanstalk with RDS MySQL.

## 📋 Table of Contents

1. [Prerequisites](#prerequisites)
2. [Option 1: AWS Elastic Beanstalk (Recommended)](#option-1-aws-elastic-beanstalk-recommended)
3. [Option 2: AWS EC2 + RDS](#option-2-aws-ec2--rds)
4. [Option 3: AWS Lambda](#option-3-aws-lambda)
5. [Database Setup](#database-setup)
6. [Environment Variables](#environment-variables)
7. [Monitoring & Logs](#monitoring--logs)
8. [Troubleshooting](#troubleshooting)

---

## Prerequisites

### AWS Account
- Active AWS account with credit card
- Appropriate IAM permissions (EC2, RDS, ElasticBeanstalk, S3)

### Local Tools
```bash
# Install AWS CLI
pip install awsebcli

# Install AWS SDK (boto3)
pip install boto3

# Configure AWS credentials
aws configure
# Enter: Access Key ID, Secret Access Key, Default region, Output format
```

### Verify Setup
```bash
aws sts get-caller-identity
eb --version
```

---

## Option 1: AWS Elastic Beanstalk (Recommended)

**Why Elastic Beanstalk?**
- ✅ Easiest deployment process
- ✅ Automatic scaling
- ✅ Load balancing included
- ✅ Built-in monitoring
- ✅ Integrates with RDS

### Step 1: Prepare Application

```bash
# Navigate to project directory
cd fraud-detection-system

# Create .ebextensions directory (already done)
# Create .gitignore entry for elastic beanstalk
echo ".elasticbeanstalk/" >> .gitignore
```

### Step 2: Initialize Elastic Beanstalk

```bash
# Initialize EB application
eb init -p python-3.11 fraud-detection --region us-east-1

# You'll be prompted:
# Select a platform: Python 3.11
# Use CodeCommit? (y/n): n
# Set SSH key? (y/n): y (recommended)
```

### Step 3: Create Environment with RDS

```bash
# Create an environment with RDS
eb create fraud-detection-prod \
  --instance-type t3.medium \
  --cname fraud-detection-app \
  --database \
  --database.engine mysql \
  --database.size 20

# This will:
# - Create EC2 instances
# - Set up RDS MySQL instance
# - Configure security groups
# - Set up load balancer
# Wait 15-20 minutes for creation
```

### Step 4: Set Environment Variables

```bash
# Set Flask environment
eb setenv FLASK_ENV=production

# Set SECRET_KEY
eb setenv SECRET_KEY=$(python -c "import secrets; print(secrets.token_hex(32))")

# Set DATABASE_URL (format: mysql+pymysql://user:pass@host/db)
# Get RDS endpoint from AWS Console or:
eb config view
# Look for: RDS_HOSTNAME, RDS_USERNAME, RDS_PASSWORD, RDS_DB_NAME

# Example:
eb setenv DATABASE_URL='mysql+pymysql://admin:password@fraud-detection.abc123.us-east-1.rds.amazonaws.com:3306/frauddetection'
```

### Step 5: Deploy Application

```bash
# Deploy to Elastic Beanstalk
eb deploy

# Monitor deployment
eb logs -all

# Open application in browser
eb open
```

### Step 6: Initialize Database

```bash
# SSH into EC2 instance
eb ssh

# Inside EC2 instance, initialize database
cd /var/app/current
python -c "from app import create_app; from config import ProductionConfig; app = create_app(ProductionConfig()); app.app_context().push(); from src.database import db; db.create_all()"

# Exit SSH
exit
```

### Verify Deployment

```bash
# Check health
eb status

# View environment details
eb config view

# View logs
eb logs

# SSH to instance for manual checks
eb ssh
```

---

## Option 2: AWS EC2 + RDS

**Manual deployment for more control**

### Step 1: Create RDS MySQL Database

```bash
# Using AWS CLI
aws rds create-db-instance \
  --db-instance-identifier fraud-detection-db \
  --db-instance-class db.t3.micro \
  --engine mysql \
  --engine-version 8.0.35 \
  --allocated-storage 20 \
  --master-username admin \
  --master-user-password YourSecurePassword \
  --db-name frauddetection \
  --publicly-accessible false

# Wait for DB creation (5-10 minutes)
aws rds describe-db-instances --db-instance-identifier fraud-detection-db
```

### Step 2: Create EC2 Instance

```bash
# Launch EC2 instance
aws ec2 run-instances \
  --image-id ami-0c55b159cbfafe1f0 \
  --instance-type t3.medium \
  --key-name your-key-pair \
  --security-groups default

# Note the InstanceId
```

### Step 3: Connect & Deploy

```bash
# SSH into instance
ssh -i your-key.pem ec2-user@your-instance-ip

# Inside EC2:
# Update system
sudo yum update -y
sudo yum install -y python3 python3-pip mysql

# Clone repository
git clone https://github.com/your-repo/fraud-detection.git
cd fraud-detection

# Install dependencies
pip install -r requirements.txt

# Set environment variables
export FLASK_ENV=production
export DATABASE_URL='mysql+pymysql://admin:password@rds-endpoint.us-east-1.rds.amazonaws.com/frauddetection'
export SECRET_KEY='your-secret-key'

# Initialize database
python -c "from app import create_app; from config import ProductionConfig; app = create_app(ProductionConfig()); app.app_context().push(); from src.database import db; db.create_all()"

# Run Gunicorn
gunicorn -w 4 -b 0.0.0.0:5000 wsgi:app
```

### Step 4: Configure Security Groups

```bash
# Allow inbound on port 5000
aws ec2 authorize-security-group-ingress \
  --group-id sg-xxxxxxxx \
  --protocol tcp \
  --port 5000 \
  --cidr 0.0.0.0/0

# RDS security group allow MySQL from EC2
aws ec2 authorize-security-group-ingress \
  --group-id sg-rds-xxxxx \
  --protocol tcp \
  --port 3306 \
  --source-group sg-ec2-xxxxx
```

---

## Option 3: AWS Lambda

**Serverless deployment for API only (no persistent UI)**

### Step 1: Create Lambda Function

```bash
# Create deployment package
pip install -r requirements.txt -t lambda_package/

# Copy application code
cp app.py lambda_package/
cp -r src/ lambda_package/
cp -r models/ lambda_package/
cp config.py lambda_package/

# Create ZIP
cd lambda_package
zip -r ../lambda-deployment.zip .
cd ..
```

### Step 2: Deploy to Lambda

```bash
# Create Lambda function
aws lambda create-function \
  --function-name fraud-detection \
  --runtime python3.11 \
  --role arn:aws:iam::ACCOUNT_ID:role/lambda-role \
  --handler wsgi.app \
  --zip-file fileb://lambda-deployment.zip \
  --timeout 60 \
  --memory-size 512 \
  --environment Variables="{FLASK_ENV=production,DATABASE_URL=mysql+pymysql://...}"
```

### Step 3: Create API Gateway

```bash
# Create API Gateway to trigger Lambda
aws apigateway create-rest-api \
  --name fraud-detection-api

# Create integration with Lambda
# (Use AWS Console for easier setup)
```

---

## Database Setup

### MySQL Connection String Formats

**For Elastic Beanstalk (RDS):**
```
mysql+pymysql://username:password@rds-endpoint.us-east-1.rds.amazonaws.com:3306/frauddetection
```

**For Local MySQL:**
```
mysql+pymysql://root:password@localhost/frauddetection
```

### Create Database Manually

```bash
# Using MySQL CLI
mysql -h rds-endpoint.amazonaws.com -u admin -p

# Inside MySQL shell
CREATE DATABASE frauddetection CHARACTER SET utf8mb4;
USE frauddetection;

# Create tables (Flask-SQLAlchemy will do this automatically)
```

### Test Connection

```python
from app import create_app
from config import ProductionConfig

app = create_app(ProductionConfig())
with app.app_context():
    from src.database import db
    db.create_all()
    print("✅ Database tables created successfully!")
```

---

## Environment Variables

### Required for Production

```env
FLASK_ENV=production
SECRET_KEY=your-very-secure-random-string
DATABASE_URL=mysql+pymysql://user:pass@host:3306/frauddetection
```

### Optional

```env
DEBUG=False
LOG_LEVEL=INFO
MAX_CONTENT_LENGTH=16777216  # 16MB max request size
```

### Setting in Elastic Beanstalk

```bash
# View current
eb printenv

# Set variables
eb setenv VAR_NAME=value

# Set multiple
eb setenv VAR1=value1 VAR2=value2 VAR3=value3
```

---

## Monitoring & Logs

### Elastic Beanstalk Logs

```bash
# Stream logs in real-time
eb logs --stream

# Download all logs
eb logs --zip

# View logs in CloudWatch
eb open  # Opens dashboard
```

### CloudWatch Metrics

```bash
# View metrics in AWS Console
# Services → CloudWatch → Dashboards
# Look for: Environment Health, CPU Utilization, Disk Usage
```

### Application Logs

```bash
# SSH into instance
eb ssh

# View application logs
tail -f /var/log/eb-activity.log
tail -f /var/log/eb-engine.log

# Exit
exit
```

---

## Scaling

### Auto-Scaling (Elastic Beanstalk)

```bash
# Enable auto-scaling
eb scale 2  # Start with 2 instances

# Configure scaling rules via console:
# Services → Elastic Beanstalk → Environment → Configuration → Capacity
```

### Manual Scaling

```bash
# Increase instances
eb scale 5

# Decrease
eb scale 2
```

---

## Cost Estimation

### Monthly Costs (Rough Estimate)

| Component | Size | Cost/Month |
|-----------|------|-----------|
| **EC2** | t3.medium | $30-40 |
| **RDS MySQL** | db.t3.micro | $15-25 |
| **Data Transfer** | 10GB | $0-2 |
| **Elastic IP** | 1 | $3 |
| **Total** | - | **$48-70** |

**Ways to Save:**
- Use `t3.micro` (Free Tier eligible)
- Enable Savings Plans
- Schedule shutdown during off-hours
- Use Multi-AZ only in production

---

## Troubleshooting

### Deployment Issues

**Error: "No space left on device"**
```bash
# SSH into instance and clean up
eb ssh
df -h  # Check disk space
sudo yum clean all
```

**Error: Database connection failed**
```bash
# Check RDS security group allows EC2
# Check DATABASE_URL environment variable
eb printenv | grep DATABASE_URL
```

**Error: Flask not found**
```bash
# Ensure requirements.txt is updated
pip freeze > requirements.txt
eb deploy
```

### Database Issues

**Can't connect to RDS**
```bash
# Check RDS status
aws rds describe-db-instances --db-instance-identifier fraud-detection-db

# Check security groups
aws ec2 describe-security-groups --group-ids sg-xxxxx
```

**Tables not created**
```bash
# SSH to instance and initialize
eb ssh
python -c "from app import create_app; app = create_app(); app.app_context().push(); from src.database import db; db.create_all()"
```

### Performance Issues

**High CPU usage**
- Increase instance type (t3.medium → t3.large)
- Enable auto-scaling

**Database slow**
- Check RDS CPU/memory in CloudWatch
- Add indexes to frequently queried columns
- Increase storage allocation

---

## Cleanup

### Delete Environment

```bash
# Keep RDS database (snapshot it first)
eb terminate fraud-detection-prod

# This will:
# - Delete EC2 instances
# - Delete Load Balancer
# - Keep RDS instance
```

### Delete RDS Database

```bash
# Create final snapshot first
aws rds create-db-snapshot \
  --db-instance-identifier fraud-detection-db \
  --db-snapshot-identifier fraud-detection-final-backup

# Then delete
aws rds delete-db-instance \
  --db-instance-identifier fraud-detection-db \
  --skip-final-snapshot
```

### Delete Elastic Beanstalk Application

```bash
eb platform list  # List all versions
eb appversion delete --version-label v1
```

---

## Next Steps

1. ✅ Set up AWS account and IAM user
2. ✅ Install AWS CLI and EB CLI
3. ✅ Deploy with Elastic Beanstalk
4. ✅ Verify application is working
5. ✅ Set up monitoring and alerts
6. ✅ Configure backups for RDS
7. ✅ Set up CI/CD pipeline (optional)
8. ✅ Configure domain name (optional)

---

## Support Resources

- **AWS Documentation**: https://docs.aws.amazon.com/
- **Elastic Beanstalk Docs**: https://docs.aws.amazon.com/elasticbeanstalk/
- **RDS Documentation**: https://docs.aws.amazon.com/rds/
- **AWS Support**: https://support.aws.amazon.com/

---

**Happy deploying on AWS! 🚀**
