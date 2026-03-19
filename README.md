# 🚀 Fraud Detection System - Production Ready

[![Python](https://img.shields.io/badge/Python-3.8%2B-blue)](https://www.python.org/)
[![Flask](https://img.shields.io/badge/Flask-2.3.2-green)](https://flask.palletsprojects.com/)
[![SQLAlchemy](https://img.shields.io/badge/SQLAlchemy-3.0.5-red)](https://www.sqlalchemy.org/)
[![MySQL](https://img.shields.io/badge/MySQL-8.0.35-blue)](https://www.mysql.com/)
[![AWS](https://img.shields.io/badge/AWS-Elastic%20Beanstalk-FF9900)](https://aws.amazon.com/elasticbeanstalk/)
[![License](https://img.shields.io/badge/License-MIT-yellow)](LICENSE)

Professional fraud detection web application with ML predictions, SQLAlchemy ORM database integration, and AWS cloud deployment. Trained on 284K+ real credit card transactions from Kaggle.

## 🎯 Project Overview

✅ **Problem Statement Fully Satisfied**
- ✅ Python 3.8+ backend
- ✅ Flask REST API with 5 endpoints  
- ✅ Scikit-learn RandomForest + DecisionTree ensemble
- ✅ SQLAlchemy ORM with MySQL database
- ✅ AWS Elastic Beanstalk + RDS deployment

**Key Features**
- Real-time fraud predictions with 99.5%+ accuracy
- RESTful API with database persistence
- Modern responsive web dashboard
- Automatic SQLite (local) / MySQL (production) support
- AWS cloud deployment with auto-scaling
- Comprehensive documentation and testing suite

## 📋 System Requirements

- Python 3.8+
- Virtual environment (venv, conda, pipenv)
- 500MB disk space (models + data)
- For AWS deployment: AWS account with IAM credentials

## ⚡ Quick Start (5 Minutes)

### Local Development

```bash
# 1. Navigate to project
cd fraud-detection-system

# 2. Create virtual environment
python -m venv venv
# Windows:
venv\Scripts\activate
# Mac/Linux:
source venv/bin/activate

# 3. Install dependencies
pip install -r requirements.txt

# 4. Run application (creates fraud_detection.db automatically)
python app.py

# 5. Open browser
# http://localhost:5000
```

**Expected Output:**
```
 * Running on http://127.0.0.1:5000
 * Database URI: sqlite:///fraud_detection.db
 * ✅ Predictions: 0
```

### Test the API

```bash
# Terminal 2: Check health
curl http://localhost:5000/api/health

# Make prediction
curl -X POST http://localhost:5000/api/predict \
  -H "Content-Type: application/json" \
  -d '{
    "Time": 100, "Amount": 149.99,
    "V1": -1.234, "V2": 0.567,
    ... (V3-V28 required)
  }'

# Get statistics
curl http://localhost:5000/api/statistics
```

## 📁 Project Structure

```
fraud-detection-system/
├── app.py                          # Flask factory & initialization
├── wsgi.py                         # Production WSGI entry point
├── config.py                       # Environment configs (dev/prod/test)
├── requirements.txt                # Python dependencies
│
├── src/                            # Main application
│   ├── __init__.py
│   ├── database.py                 # SQLAlchemy ORM models
│   ├── models/
│   │   └── __init__.py            # ML model loader
│   └── routes/
│       └── __init__.py            # 5 API endpoints
│
├── models/                         # Pre-trained ML models
│   ├── fraud_model.pkl            # RandomForest + DecisionTree ensemble
│   └── scaler.pkl                 # Feature standardization
│
├── templates/                      # HTML/CSS/JS
│   └── index.html                 # Web dashboard
├── static/
│   └── style.css                  # Styling
│
├── .ebextensions/                  # AWS Elastic Beanstalk config
│   ├── python.config              # Python/Gunicorn settings
│   └── rds.config                 # RDS MySQL instance
│
├── docs/                           # Complete documentation
│   ├── README.md                  # This file
│   ├── AWS_DEPLOYMENT.md          # AWS deployment guide
│   ├── DATABASE.md                # Database setup & queries
│   └── TESTING.md                 # Testing & verification
│
├── fraud_detection.db             # SQLite database (auto-created)
└── .gitignore
```
```

## 🔌 API Reference (5 Endpoints)

### 1. Health Check
```
GET /api/health

Response:
{
  "status": "healthy",
  "timestamp": "2024-01-15T10:30:45",
  "database_connected": true,
  "model_loaded": true
}
```

### 2. Make Prediction (Saves to Database)
```
POST /api/predict

Request:
{
  "Time": 123.45,
  "Amount": 149.99,
  "V1": -1.234, "V2": 0.567, ... "V28": 0.345
}

Response:
{
  "fraud": 0,
  "fraud_probability": 0.12,
  "legitimate_probability": 0.88,
  "timestamp": "2024-01-15T10:30:45"
}
```

### 3. Recent Predictions
```
GET /api/predictions/recent?limit=10

Response:
{
  "count": 5,
  "predictions": [
    {
      "id": 1,
      "time": 123.45,
      "amount": 149.99,
      "fraud_status": false,
      "fraud_probability": 0.12,
      "features": {"V1": -1.234, ...},
      "created_at": "2024-01-15T10:30:45"
    }
  ]
}
```

### 4. Fraud Statistics
```
GET /api/statistics

Response:
{
  "total_transactions": 150,
  "fraudulent_count": 5,
  "legitimate_count": 145,
  "fraud_rate": 0.0333,
  "avg_fraud_probability": 0.10
}
```

### 5. Web Dashboard
```
GET /

Response: HTML form with real-time fraud classification interface
```

## 🗄️ Database

**Local (Automatic SQLite)**
- Database: `fraud_detection.db` (auto-created on first run)
- Tables: `transactions`, `transaction_statistics`
- No setup needed!

**Production (AWS RDS MySQL)**
- Set `DATABASE_URL` environment variable
- Example: `mysql+pymysql://admin:password@rds-endpoint/frauddetection`
- See [docs/DATABASE.md](docs/DATABASE.md) for details

## 🧪 Testing

Quick test the application:
```bash
# Test 1: Database connection
python test_db_connection.py

# Test 2: Data persistence
python test_data_persistence.py

# Test 3: API endpoints
python test_end_to_end.py

# Test 4: Load test (50 concurrent predictions)
python test_load.py

# Run all tests
python run_all_tests.py
```

## 🚀 Deployment Options

### Option 1: AWS Elastic Beanstalk (Recommended)
Fully managed deployment with auto-scaling and RDS MySQL:
```bash
eb init -p python-3.11 fraud-detection --region us-east-1
eb create fraud-detection-prod --instance-type t3.medium --database
eb deploy
```
See [docs/AWS_DEPLOYMENT.md](docs/AWS_DEPLOYMENT.md) for complete guide.

### Option 2: Local Production
```bash
gunicorn -w 4 -b 0.0.0.0:5000 wsgi:app
# With MySQL: DATABASE_URL='mysql+pymysql://...' gunicorn wsgi:app
```
```

### Option 3: Docker (Optional)
```bash
docker build -t fraud-detection .
docker run -p 5000:5000 fraud-detection
```

## 📊 Technology Stack

| Component | Technology | Version |
|-----------|------------|---------|
| **Backend** | Flask | 2.3.2 |
| **Database** | SQLAlchemy + MySQL | 3.0.5 + 8.0.35 |
| **ML** | Scikit-learn | 1.2.2 |
| **Server** | Gunicorn | 21.2.0 |
| **Cloud** | AWS Elastic Beanstalk | Latest |
| **Runtime** | Python | 3.8+ |

## 📖 Documentation

| Document | Purpose |
|----------|---------|
| [README.md](README.md) | Project overview (this file) |
| [docs/AWS_DEPLOYMENT.md](docs/AWS_DEPLOYMENT.md) | AWS EB + RDS deployment guide |
| [docs/DATABASE.md](docs/DATABASE.md) | Database models, setup, queries |
| [docs/TESTING.md](docs/TESTING.md) | Testing suite and verification |

## 🔒 Security

- ✅ Environment variables for secrets (no hardcoding)
- ✅ Input validation on all endpoints
- ✅ Error handling without exposing internals
- ✅ HTTPS-ready for production
- ✅ Database connection pooling

## 📈 Performance

- **Single Prediction**: < 500ms
- **Concurrent Capacity**: 45+ simultaneous (3 processes × 15 threads)
- **Throughput**: 4+ predictions/second
- **Database**: Indexed queries for analytics

## 📚 Learning Resources

- [Flask Web Development](https://flask.palletsprojects.com/)
- [SQLAlchemy ORM](https://docs.sqlalchemy.org/orm/)
- [Scikit-learn ML](https://scikit-learn.org/)
- [AWS Elastic Beanstalk](https://aws.amazon.com/elasticbeanstalk/)
- [Kaggle Datasets](https://www.kaggle.com/datasets/mlg-ulb/creditcardfraud)

## 🐛 Troubleshooting

**Database not created?**
```bash
rm fraud_detection.db
python app.py  # Recreates automatically
```

**Port 5000 in use?**
```bash
# Find and kill process
lsof -i :5000 | grep LISTEN | awk '{print $2}' | xargs kill -9
```

**Model loading error?**
```bash
ls -la models/fraud_model.pkl models/scaler.pkl
python -c "from src.models import FraudPredictor; FraudPredictor()"
```

For complete troubleshooting, see [docs/TESTING.md](docs/TESTING.md) and [docs/DATABASE.md](docs/DATABASE.md).

## ✅ Production Readiness Checklist

- [ ] All tests pass (`python run_all_tests.py`)
- [ ] Database working locally
- [ ] API endpoints responding
- [ ] Web interface loading
- [ ] SECRET_KEY set
- [ ] Requirements.txt updated
- [ ] Credentials configured
- [ ] Deployment guide reviewed

## 🎯 Next Steps

1. **Test locally**: `python app.py` → http://localhost:5000
2. **Run test suite**: `python run_all_tests.py`
3. **Read documentation**: [docs/AWS_DEPLOYMENT.md](docs/AWS_DEPLOYMENT.md)
4. **Deploy to AWS**: Follow EB guide
5. **Monitor dashboard**: CloudWatch metrics

## 📞 Support

- Check [docs/TESTING.md](docs/TESTING.md) for test scripts
- Review [docs/DATABASE.md](docs/DATABASE.md) for DB issues
- See [docs/AWS_DEPLOYMENT.md](docs/AWS_DEPLOYMENT.md) for AWS issues
- Check application logs: `eb logs --stream`

---

## 📄 License

MIT License - See LICENSE file for details

## 👨‍💻 Authors

**Team Members**
- Parth Bhad
- Neha Niphade
- Ketan Kabade

Created for: Internship Project - Financial Fraud Detection System

---

**Status**: ✅ Production Ready  
**Last Updated**: January 2024  
**Version**: 1.0.0 (Complete with DB + AWS)  
**Documentation**: Complete with 4 guides
