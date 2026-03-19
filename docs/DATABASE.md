# 🗄️ Database Documentation

Complete guide to the fraud detection system's database architecture, setup, and usage.

## 📋 Table of Contents

1. [Database Architecture](#database-architecture)
2. [Models & Schemas](#models--schemas)
3. [Local Setup](#local-setup)
4. [Production Setup](#production-setup)
5. [API Endpoints](#api-endpoints)
6. [Queries & Analytics](#queries--analytics)
7. [Troubleshooting](#troubleshooting)

---

## Database Architecture

### Technology Stack
- **ORM**: SQLAlchemy 3.0.5 (Python SQL abstraction)
- **Local Database**: SQLite (automatic, file-based)
- **Production Database**: MySQL 8.0.35 (AWS RDS)
- **Driver**: mysql-connector-python (for MySQL)

### Database Selection

| Environment | Database | Location | Use Case |
|-------------|----------|----------|----------|
| **Development** | SQLite | `fraud_detection.db` | Local testing |
| **Testing** | In-Memory SQLite | `:memory:` | Unit tests |
| **Production** | MySQL | AWS RDS | Live application |

### How Environment Selection Works

```python
# In config.py
class DevelopmentConfig(Config):
    SQLALCHEMY_DATABASE_URI = os.environ.get('DATABASE_URL') or 'sqlite:///fraud_detection.db'

class ProductionConfig(Config):
    SQLALCHEMY_DATABASE_URI = os.environ.get('DATABASE_URL')  # Must be set

class TestingConfig(Config):
    SQLALCHEMY_DATABASE_URI = 'sqlite:///:memory:'
```

**Process:**
1. App checks `FLASK_ENV` environment variable
2. Loads corresponding config class
3. Uses `DATABASE_URL` if set, otherwise uses default
4. SQLAlchemy handles SQL dialect automatically (SQLite vs MySQL)

---

## Models & Schemas

### 1. Transaction Model

Stores every fraud detection prediction with full context.

```python
class Transaction(db.Model):
    __tablename__ = 'transactions'
    
    # Primary Key
    id = db.Column(db.Integer, primary_key=True)
    
    # Transaction Details
    time = db.Column(db.Float, nullable=False)              # Seconds in dataset
    amount = db.Column(db.Float, nullable=False)            # $USD
    
    # Features (28 PCA components + Time + Amount = 30 total)
    features_json = db.Column(db.Text, nullable=False)      # JSON string of V1-V28
    
    # Prediction Results
    fraud_status = db.Column(db.Boolean, nullable=False)    # True=Fraud, False=Legitimate
    fraud_probability = db.Column(db.Float, nullable=False) # 0.0-1.0
    legitimate_probability = db.Column(db.Float)            # 0.0-1.0
    
    # Timestamps
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # Relationships
    statistics = db.relationship('TransactionStatistics', back_populates='transactions')
```

**Example Record:**
```json
{
  "id": 1,
  "time": 123.45,
  "amount": 149.99,
  "features_json": "{\"V1\": -1.234, \"V2\": 0.567, ...}",
  "fraud_status": false,
  "fraud_probability": 0.12,
  "legitimate_probability": 0.88,
  "created_at": "2024-01-15T10:30:45",
  "updated_at": "2024-01-15T10:30:45"
}
```

### 2. TransactionStatistics Model

Daily rollup of fraud statistics for analytics.

```python
class TransactionStatistics(db.Model):
    __tablename__ = 'transaction_statistics'
    
    # Primary Key
    id = db.Column(db.Integer, primary_key=True)
    
    # Date Reference
    date = db.Column(db.Date, unique=True, nullable=False)
    
    # Aggregated Counts
    total_transactions = db.Column(db.Integer, default=0)
    fraudulent_count = db.Column(db.Integer, default=0)
    legitimate_count = db.Column(db.Integer, default=0)
    
    # Aggregated Metrics
    avg_fraud_probability = db.Column(db.Float)
    total_amount_analyzed = db.Column(db.Float, default=0.0)
    
    # Timestamps
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
```

**Example Record:**
```json
{
  "id": 1,
  "date": "2024-01-15",
  "total_transactions": 150,
  "fraudulent_count": 5,
  "legitimate_count": 145,
  "avg_fraud_probability": 0.10,
  "total_amount_analyzed": 18750.00,
  "created_at": "2024-01-15T00:00:00"
}
```

---

## Local Setup

### 1. Automatic Setup (Recommended)

```bash
# No setup needed! SQLite is created automatically
python app.py

# This creates:
# - fraud_detection.db (in project root)
# - transactions table
# - transaction_statistics table
```

### 2. Manual SQLite Setup

```bash
# If you want to reset the database
rm fraud_detection.db

# Run app to recreate
python app.py
```

### 3. Inspect Local Database

```python
# Python script to view data
python

from app import create_app

app = create_app()
with app.app_context():
    from src.database import db, Transaction
    
    # Get all transactions
    transactions = Transaction.query.all()
    print(f"Total transactions: {len(transactions)}")
    
    # Get last 5 predictions
    recent = Transaction.query.order_by(Transaction.created_at.desc()).limit(5).all()
    for t in recent:
        print(f"ID: {t.id}, Fraud: {t.fraud_status}, Amount: ${t.amount}")
    
    # Get fraud statistics
    fraud_count = db.session.query(Transaction).filter(Transaction.fraud_status == True).count()
    total_count = Transaction.query.count()
    print(f"Fraud rate: {fraud_count/total_count*100:.2f}%")
```

### 4. Using SQLite Browser (GUI)

```bash
# Install DB Browser for SQLite
# Windows: https://sqlitebrowser.org/
# Mac: brew install db-browser-for-sqlite
# Linux: sudo apt install sqlitebrowser

# Open the database
sqlitebrowser fraud_detection.db
```

---

## Production Setup

### AWS RDS MySQL

#### 1. Create RDS Instance (Manual)

```bash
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
```

#### 2. Get RDS Endpoint

```bash
aws rds describe-db-instances \
  --db-instance-identifier fraud-detection-db \
  --query 'DBInstances[0].Endpoint.Address'

# Output: your-db.abc123.us-east-1.rds.amazonaws.com
```

#### 3. Set DATABASE_URL Environment Variable

```bash
# Format: mysql+pymysql://user:password@host:port/database
export DATABASE_URL='mysql+pymysql://admin:YourSecurePassword@your-db.abc123.us-east-1.rds.amazonaws.com:3306/frauddetection'

# Test connection
python -c "from app import create_app; from config import ProductionConfig; app = create_app(ProductionConfig()); print('✅ Connected!' if app.config['SQLALCHEMY_DATABASE_URI'] else 'Failed')"
```

#### 4. Initialize Database Tables

```bash
python -c "
from app import create_app
from config import ProductionConfig

app = create_app(ProductionConfig())
with app.app_context():
    from src.database import db
    db.create_all()
    print('✅ Tables created successfully!')
"
```

#### 5. Verify Connection

```bash
# Using MySQL CLI
mysql -h your-db.abc123.us-east-1.rds.amazonaws.com -u admin -p

# Inside mysql shell
USE frauddetection;
SHOW TABLES;
DESCRIBE transactions;
```

---

## API Endpoints

### 1. Make Prediction (POST)

**Endpoint:** `POST /api/predict`

**Request:**
```json
{
  "Time": 123.45,
  "Amount": 149.99,
  "V1": -1.234,
  "V2": 0.567,
  ...
  "V28": 0.345
}
```

**Response:**
```json
{
  "fraud": 0,
  "fraud_probability": 0.12,
  "legitimate_probability": 0.88,
  "timestamp": "2024-01-15T10:30:45.123456"
}
```

**What Happens:**
1. ✅ Validates input (all 30 features required)
2. ✅ Makes prediction using ML model
3. ✅ **Saves to database** (Transaction record)
4. ✅ Returns probability and classification
5. ✅ Graceful error handling if database save fails

---

### 2. Get Recent Predictions (GET)

**Endpoint:** `GET /api/predictions/recent?limit=10`

**Parameters:**
- `limit` (optional, default=10): Number of recent predictions to retrieve

**Response:**
```json
{
  "count": 5,
  "predictions": [
    {
      "id": 100,
      "time": 123.45,
      "amount": 149.99,
      "fraud_status": false,
      "fraud_probability": 0.12,
      "legitimate_probability": 0.88,
      "features": {
        "V1": -1.234,
        "V2": 0.567,
        ...
      },
      "created_at": "2024-01-15T10:30:45"
    },
    ...
  ]
}
```

---

### 3. Get Statistics (GET)

**Endpoint:** `GET /api/statistics`

**Response:**
```json
{
  "total_transactions": 150,
  "fraudulent_count": 5,
  "legitimate_count": 145,
  "fraud_rate": 0.0333,
  "avg_fraud_probability": 0.10,
  "min_fraud_probability": 0.02,
  "max_fraud_probability": 0.95,
  "oldest_prediction": "2024-01-15T08:00:00",
  "latest_prediction": "2024-01-15T10:30:45"
}
```

---

### 4. Health Check (GET)

**Endpoint:** `GET /api/health`

**Response:**
```json
{
  "status": "healthy",
  "timestamp": "2024-01-15T10:30:45",
  "database_connected": true,
  "model_loaded": true,
  "version": "1.0.0"
}
```

---

## Queries & Analytics

### Using SQLAlchemy ORM

```python
from app import create_app
from src.database import db, Transaction, TransactionStatistics
from datetime import datetime, timedelta

app = create_app()

with app.app_context():
    # 1. Count fraud vs legitimate
    fraud_count = Transaction.query.filter(Transaction.fraud_status == True).count()
    legitimate_count = Transaction.query.filter(Transaction.fraud_status == False).count()
    print(f"Fraud: {fraud_count}, Legitimate: {legitimate_count}")
    
    # 2. Average fraud probability
    avg_fraud_prob = db.session.query(db.func.avg(Transaction.fraud_probability)).scalar()
    print(f"Average fraud probability: {avg_fraud_prob:.4f}")
    
    # 3. Total amount analyzed
    total_amount = db.session.query(db.func.sum(Transaction.amount)).scalar()
    print(f"Total amount: ${total_amount:.2f}")
    
    # 4. Predictions in last 24 hours
    yesterday = datetime.utcnow() - timedelta(days=1)
    recent_count = Transaction.query.filter(Transaction.created_at > yesterday).count()
    print(f"Predictions in last 24 hours: {recent_count}")
    
    # 5. High-risk transactions (fraud_probability > 0.8)
    high_risk = Transaction.query.filter(Transaction.fraud_probability > 0.8).all()
    print(f"High-risk transactions: {len(high_risk)}")
    
    # 6. Average transaction amount
    avg_amount = db.session.query(db.func.avg(Transaction.amount)).scalar()
    print(f"Average transaction: ${avg_amount:.2f}")
```

### Using Raw SQL

```python
from app import create_app
from src.database import db

app = create_app()

with app.app_context():
    # Raw SQL query
    result = db.session.execute("""
        SELECT fraud_status, COUNT(*) as count, AVG(amount) as avg_amount
        FROM transactions
        GROUP BY fraud_status
    """)
    
    for row in result:
        print(f"Status: {row['fraud_status']}, Count: {row['count']}, Avg Amount: ${row['avg_amount']}")
```

---

## Troubleshooting

### Issue: Database Not Created

**Symptom:** `FileNotFoundError: fraud_detection.db`

**Solution:**
```bash
# Run app once
python app.py

# Or manually create
python -c "
from app import create_app

app = create_app()
with app.app_context():
    from src.database import db
    db.create_all()
    print('✅ Database created!')
"
```

---

### Issue: "No Module Named 'src.database'"

**Symptom:** `ModuleNotFoundError: No module named 'src'`

**Solution:**
```bash
# Ensure src/ has __init__.py
touch src/__init__.py

# Verify file exists
ls -la src/

# Should show:
# __init__.py
# database.py
# models/
# routes/
```

---

### Issue: MySQL Connection Failed

**Symptom:** `Can't connect to MySQL server on 'host'`

**Solution:**
```bash
# 1. Verify DATABASE_URL format
echo $DATABASE_URL
# Should be: mysql+pymysql://user:pass@host:3306/dbname

# 2. Test connection manually
mysql -h host -u user -p

# 3. Check RDS security group
aws ec2 describe-security-groups --group-ids sg-xxxxx

# 4. Verify RDS instance is available
aws rds describe-db-instances --db-instance-identifier fraud-detection-db
```

---

### Issue: "Transactions Table Already Exists"

**Symptom:** `Table 'transactions' already exists`

**Solution:**
```bash
# Drop and recreate (WARNING: deletes data!)
python -c "
from app import create_app

app = create_app()
with app.app_context():
    from src.database import db
    db.drop_all()
    db.create_all()
    print('✅ Tables reset!')
"
```

---

### Issue: Data Not Being Saved

**Symptom:** Database is empty after making predictions

**Check:**
```python
from app import create_app
from src.database import db, Transaction

app = create_app()
with app.app_context():
    count = Transaction.query.count()
    print(f"Total records: {count}")
    
    # Check if data is in database
    recent = Transaction.query.order_by(Transaction.created_at.desc()).first()
    if recent:
        print(f"Last record: {recent.id} at {recent.created_at}")
    else:
        print("No records found")
```

**Common Causes:**
1. Database URL incorrect
2. Database server not running
3. Prediction endpoint not being called
4. Exception during save (check app logs)

---

## Backup & Export

### SQLite Backup

```bash
# Simple copy
cp fraud_detection.db fraud_detection.db.backup

# Or gzip
gzip fraud_detection.db -c > fraud_detection.db.gz
```

### MySQL Backup

```bash
# Dump database
mysqldump -h host -u admin -p frauddetection > backup.sql

# Restore from backup
mysql -h host -u admin -p frauddetection < backup.sql
```

### Export to CSV

```python
import csv
from app import create_app
from src.database import Transaction

app = create_app()
with app.app_context():
    transactions = Transaction.query.all()
    
    with open('predictions_export.csv', 'w', newline='') as f:
        writer = csv.writer(f)
        writer.writerow(['ID', 'Time', 'Amount', 'Fraud', 'Probability', 'Created'])
        
        for t in transactions:
            writer.writerow([
                t.id, t.time, t.amount, 
                t.fraud_status, t.fraud_probability, 
                t.created_at
            ])
    
    print(f"✅ Exported {len(transactions)} records to predictions_export.csv")
```

---

## Performance Tips

### Database Indexes

```python
# Already added in src/database.py:
# - Primary key on id
# - Index on fraud_status (for analytics queries)
# - Index on created_at (for time-range queries)
```

### Query Optimization

```python
# ❌ Don't: Load all records and filter in Python
all_transactions = Transaction.query.all()
frauds = [t for t in all_transactions if t.fraud_status]

# ✅ Do: Filter in database
frauds = Transaction.query.filter(Transaction.fraud_status == True).all()
```

### Connection Pooling

SQLAlchemy automatically handles connection pooling for MySQL:
```python
# In config.py:
SQLALCHEMY_ENGINE_OPTIONS = {
    'pool_size': 10,           # Number of connections to keep
    'pool_recycle': 3600,      # Recycle connections every hour
    'pool_pre_ping': True      # Test connections before use
}
```

---

## Next Steps

1. ✅ Set up local SQLite database
2. ✅ Test predictions are being saved
3. ✅ Deploy to AWS and create RDS database
4. ✅ Configure DATABASE_URL in production
5. ✅ Set up automated backups
6. ✅ Monitor database performance

---

**Database setup complete! Your application is now storing all predictions for audit and analytics. 🎉**
