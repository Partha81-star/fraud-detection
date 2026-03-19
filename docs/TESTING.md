# 🧪 Testing & Verification Guide

Complete guide to test the fraud detection system's database integration and API endpoints.

## 📋 Table of Contents

1. [Quick Start Test](#quick-start-test)
2. [Local Database Testing](#local-database-testing)
3. [API Endpoint Testing](#api-endpoint-testing)
4. [Integration Tests](#integration-tests)
5. [Load Testing](#load-testing)
6. [Production Readiness Checklist](#production-readiness-checklist)

---

## Quick Start Test

### 1. Run the Application

```bash
# Navigate to project directory
cd fraud-detection-system

# Run Flask app
python app.py
```

**Expected Output:**
```
 * Serving Flask app 'app'
 * Debug mode: on
 * Running on http://127.0.0.1:5000
 * Database URI: sqlite:///fraud_detection.db
 * Database tables created successfully!
```

### 2. Access the Web Interface

```bash
# Open browser
http://localhost:5000
```

**Expected Result:**
- ✅ Web form loads with input fields
- ✅ "Sample Data" buttons work
- ✅ Can enter manual values
- ✅ "Analyze Transaction" button processes data

### 3. Make a Test Prediction

```bash
# Click "Sample Data" to populate fields automatically
# Or enter manual values:
# - Time: 100
# - Amount: 149.99
# - V1 through V28: Random values between -3 and 3

# Click "Analyze Transaction"
# Expected: Shows "Legitimate" or "Fraud" classification
```

### 4. Verify Database Was Created

```bash
# Open new terminal
cd fraud-detection-system

# Check if database file exists
ls -la fraud_detection.db

# Should output:
# -rw-r--r-- 1 user group 20480 Jan 15 10:30 fraud_detection.db
```

---

## Local Database Testing

### Test 1: Verify Database Connection

```python
# File: test_db_connection.py

from app import create_app
from config import DevelopmentConfig

app = create_app(DevelopmentConfig())

with app.app_context():
    from src.database import db
    
    # Test 1: Database URI
    db_uri = app.config['SQLALCHEMY_DATABASE_URI']
    print(f"✅ Database URI: {db_uri}")
    
    # Test 2: Connection
    try:
        db.session.execute("SELECT 1")
        print("✅ Database connection successful")
    except Exception as e:
        print(f"❌ Database connection failed: {e}")
    
    # Test 3: Tables exist
    from sqlalchemy import inspect
    inspector = inspect(db.engine)
    tables = inspector.get_table_names()
    print(f"✅ Tables created: {tables}")
    
    # Test 4: Columns
    if 'transactions' in tables:
        columns = [col['name'] for col in inspector.get_columns('transactions')]
        print(f"✅ Transaction columns: {columns}")
```

**Run:**
```bash
python test_db_connection.py
```

**Expected:**
```
✅ Database URI: sqlite:///fraud_detection.db
✅ Database connection successful
✅ Tables created: ['transaction_statistics', 'transactions']
✅ Transaction columns: ['id', 'time', 'amount', 'features_json', 'fraud_status', ...]
```

---

### Test 2: Verify Data Persistence

```python
# File: test_data_persistence.py

from app import create_app
from src.database import db, Transaction
import json

app = create_app()

with app.app_context():
    # Get initial count
    initial_count = Transaction.query.count()
    print(f"Initial records: {initial_count}")
    
    # Create a test transaction
    test_transaction = Transaction(
        time=123.45,
        amount=99.99,
        features_json=json.dumps({f'V{i}': 0.5 for i in range(1, 29)}),
        fraud_status=False,
        fraud_probability=0.15,
        legitimate_probability=0.85
    )
    
    # Save to database
    db.session.add(test_transaction)
    db.session.commit()
    
    new_id = test_transaction.id
    print(f"✅ Created transaction with ID: {new_id}")
    
    # Retrieve from database
    retrieved = Transaction.query.get(new_id)
    print(f"✅ Retrieved: ID={retrieved.id}, Amount=${retrieved.amount}, Fraud={retrieved.fraud_status}")
    
    # Verify persistence
    final_count = Transaction.query.count()
    print(f"✅ Final record count: {initial_count} → {final_count}")
    
    if final_count == initial_count + 1:
        print("✅ Data persistence verified!")
    else:
        print("❌ Data persistence failed!")
```

**Run:**
```bash
python test_data_persistence.py
```

**Expected:**
```
Initial records: 0
✅ Created transaction with ID: 1
✅ Retrieved: ID=1, Amount=$99.99, Fraud=False
✅ Final record count: 0 → 1
✅ Data persistence verified!
```

---

## API Endpoint Testing

### Test 1: Health Check Endpoint

```bash
# Terminal 1: Run app
python app.py

# Terminal 2: Test health endpoint
curl -X GET http://localhost:5000/api/health
```

**Expected Response:**
```json
{
  "status": "healthy",
  "timestamp": "2024-01-15T10:30:45.123456",
  "database_connected": true,
  "model_loaded": true,
  "version": "1.0.0"
}
```

---

### Test 2: Prediction Endpoint

```bash
# Create test_prediction.json
cat > test_prediction.json << 'EOF'
{
  "Time": 100,
  "Amount": 149.99,
  "V1": -1.234, "V2": 0.567, "V3": -0.123, "V4": 1.234, "V5": 0.567,
  "V6": -0.234, "V7": 0.123, "V8": -0.456, "V9": 0.789, "V10": -0.321,
  "V11": 0.654, "V12": -0.987, "V13": 0.111, "V14": -0.222, "V15": 0.333,
  "V16": -0.444, "V17": 0.555, "V18": -0.666, "V19": 0.777, "V20": -0.888,
  "V21": 0.999, "V22": -0.111, "V23": 0.222, "V24": -0.333, "V25": 0.444,
  "V26": -0.555, "V27": 0.666, "V28": -0.777
}
EOF

# Make prediction
curl -X POST http://localhost:5000/api/predict \
  -H "Content-Type: application/json" \
  -d @test_prediction.json
```

**Expected Response:**
```json
{
  "fraud": 0,
  "fraud_probability": 0.15,
  "legitimate_probability": 0.85,
  "timestamp": "2024-01-15T10:30:45.123456"
}
```

---

### Test 3: Recent Predictions Endpoint

```bash
# Get last 5 predictions
curl -X GET "http://localhost:5000/api/predictions/recent?limit=5"
```

**Expected Response:**
```json
{
  "count": 1,
  "predictions": [
    {
      "id": 1,
      "time": 100.0,
      "amount": 149.99,
      "fraud_status": false,
      "fraud_probability": 0.15,
      "legitimate_probability": 0.85,
      "features": {
        "V1": -1.234,
        "V2": 0.567,
        ...
      },
      "created_at": "2024-01-15T10:30:45.123456"
    }
  ]
}
```

---

### Test 4: Statistics Endpoint

```bash
# Get fraud statistics
curl -X GET http://localhost:5000/api/statistics
```

**Expected Response:**
```json
{
  "total_transactions": 1,
  "fraudulent_count": 0,
  "legitimate_count": 1,
  "fraud_rate": 0.0,
  "avg_fraud_probability": 0.15,
  "min_fraud_probability": 0.15,
  "max_fraud_probability": 0.15,
  "oldest_prediction": "2024-01-15T10:30:45.123456",
  "latest_prediction": "2024-01-15T10:30:45.123456"
}
```

---

## Integration Tests

### Test 1: End-to-End Web Flow

```python
# File: test_end_to_end.py

import requests
import json
import time

BASE_URL = "http://localhost:5000"

def test_health_check():
    """Test 1: Health check"""
    response = requests.get(f"{BASE_URL}/api/health")
    assert response.status_code == 200
    data = response.json()
    assert data['database_connected'] == True
    print("✅ Health check passed")

def test_prediction():
    """Test 2: Make prediction and save to database"""
    payload = {
        "Time": 100, "Amount": 149.99,
        "V1": -1.234, "V2": 0.567, "V3": -0.123, "V4": 1.234, "V5": 0.567,
        "V6": -0.234, "V7": 0.123, "V8": -0.456, "V9": 0.789, "V10": -0.321,
        "V11": 0.654, "V12": -0.987, "V13": 0.111, "V14": -0.222, "V15": 0.333,
        "V16": -0.444, "V17": 0.555, "V18": -0.666, "V19": 0.777, "V20": -0.888,
        "V21": 0.999, "V22": -0.111, "V23": 0.222, "V24": -0.333, "V25": 0.444,
        "V26": -0.555, "V27": 0.666, "V28": -0.777
    }
    
    response = requests.post(f"{BASE_URL}/api/predict", json=payload)
    assert response.status_code == 200
    data = response.json()
    assert 'fraud' in data
    assert 'fraud_probability' in data
    print("✅ Prediction passed")

def test_recent_predictions():
    """Test 3: Retrieve recent predictions"""
    response = requests.get(f"{BASE_URL}/api/predictions/recent?limit=10")
    assert response.status_code == 200
    data = response.json()
    assert data['count'] > 0
    assert len(data['predictions']) > 0
    print(f"✅ Recent predictions passed ({data['count']} records)")

def test_statistics():
    """Test 4: Get statistics"""
    response = requests.get(f"{BASE_URL}/api/statistics")
    assert response.status_code == 200
    data = response.json()
    assert 'total_transactions' in data
    assert 'fraudulent_count' in data
    assert 'fraud_rate' in data
    print(f"✅ Statistics passed (Total: {data['total_transactions']})")

if __name__ == "__main__":
    try:
        test_health_check()
        test_prediction()
        test_recent_predictions()
        test_statistics()
        print("\n🎉 All integration tests passed!")
    except AssertionError as e:
        print(f"\n❌ Test failed: {e}")
    except Exception as e:
        print(f"\n❌ Error: {e}")
```

**Run:**
```bash
# Terminal 1: Keep app running
python app.py

# Terminal 2: Run tests
python test_end_to_end.py
```

**Expected:**
```
✅ Health check passed
✅ Prediction passed
✅ Recent predictions passed (1 records)
✅ Statistics passed (Total: 1)

🎉 All integration tests passed!
```

---

## Load Testing

### Test: Multiple Predictions

```python
# File: test_load.py

import requests
import json
import time
from concurrent.futures import ThreadPoolExecutor, as_completed

BASE_URL = "http://localhost:5000"
NUM_PREDICTIONS = 50

def make_prediction(index):
    """Make a single prediction"""
    payload = {
        "Time": 100 + index, "Amount": 149.99 + index,
        "V1": -1.234, "V2": 0.567, "V3": -0.123, "V4": 1.234, "V5": 0.567,
        "V6": -0.234, "V7": 0.123, "V8": -0.456, "V9": 0.789, "V10": -0.321,
        "V11": 0.654, "V12": -0.987, "V13": 0.111, "V14": -0.222, "V15": 0.333,
        "V16": -0.444, "V17": 0.555, "V18": -0.666, "V19": 0.777, "V20": -0.888,
        "V21": 0.999, "V22": -0.111, "V23": 0.222, "V24": -0.333, "V25": 0.444,
        "V26": -0.555, "V27": 0.666, "V28": -0.777
    }
    
    try:
        response = requests.post(f"{BASE_URL}/api/predict", json=payload, timeout=5)
        return response.status_code == 200
    except Exception as e:
        return False

def test_concurrent_predictions():
    """Test multiple concurrent predictions"""
    start_time = time.time()
    
    with ThreadPoolExecutor(max_workers=10) as executor:
        futures = [executor.submit(make_prediction, i) for i in range(NUM_PREDICTIONS)]
        results = [future.result() for future in as_completed(futures)]
    
    elapsed_time = time.time() - start_time
    success_count = sum(results)
    
    print(f"Predictions processed: {success_count}/{NUM_PREDICTIONS}")
    print(f"Time elapsed: {elapsed_time:.2f} seconds")
    print(f"Throughput: {success_count/elapsed_time:.1f} predictions/sec")
    
    # Verify all saved to database
    response = requests.get(f"{BASE_URL}/api/statistics")
    stats = response.json()
    print(f"\nDatabase statistics:")
    print(f"Total records: {stats['total_transactions']}")
    print(f"Fraudulent: {stats['fraudulent_count']}")
    print(f"Legitimate: {stats['legitimate_count']}")

if __name__ == "__main__":
    test_concurrent_predictions()
```

**Run:**
```bash
pip install requests  # If not already installed
python test_load.py
```

**Expected:**
```
Predictions processed: 50/50
Time elapsed: 12.34 seconds
Throughput: 4.1 predictions/sec

Database statistics:
Total records: 50
Fraudulent: 2
Legitimate: 48
```

---

## Production Readiness Checklist

### ✅ Database Configuration

- [ ] SQLite working locally (automatic)
- [ ] Tables created with all columns
- [ ] Data persists across app restarts
- [ ] Indexes are properly set up

```bash
# Verify
python test_db_connection.py
```

### ✅ API Endpoints

- [ ] `/api/health` returns database_connected: true
- [ ] `/api/predict` saves transactions to database
- [ ] `/api/predictions/recent` retrieves saved data
- [ ] `/api/statistics` shows correct aggregations

```bash
# Verify
curl http://localhost:5000/api/health | jq .
curl http://localhost:5000/api/statistics | jq .
```

### ✅ Web Interface

- [ ] Form loads without errors
- [ ] Sample data buttons work
- [ ] Manual input validation works
- [ ] Predictions display correctly
- [ ] No console errors (F12)

### ✅ Error Handling

- [ ] Missing fields return 400 Bad Request
- [ ] Invalid JSON returns 400 Bad Request
- [ ] Database failures don't crash app
- [ ] All errors logged properly

### ✅ Performance

- [ ] Single prediction < 500ms
- [ ] 10 concurrent predictions complete
- [ ] Database queries are optimized
- [ ] No memory leaks after 100+ predictions

### ✅ Dependencies

```bash
# Verify all required packages installed
pip list | grep -E "Flask|SQLAlchemy|scikit|mysql|gunicorn"
```

Expected:
```
Flask==2.3.2
Flask-SQLAlchemy==3.0.5
mysql-connector-python==8.0.33
scikit-learn==1.2.2
gunicorn==21.2.0
python-dotenv==1.0.0
```

### ✅ Environment Variables

```bash
# Verify settings for production
echo "FLASK_ENV: $FLASK_ENV"
echo "DATABASE_URL: $DATABASE_URL"  # Should be set for production
echo "SECRET_KEY: ${SECRET_KEY:0:10}***"  # Don't print full key
```

---

## Automated Testing Script

```python
# File: run_all_tests.py

import subprocess
import sys

tests = [
    ("Database Connection", "python test_db_connection.py"),
    ("Data Persistence", "python test_data_persistence.py"),
    ("Integration Tests", "python test_end_to_end.py"),
    ("Load Test", "python test_load.py")
]

print("🧪 Running All Tests...\n")

passed = 0
failed = 0

for test_name, command in tests:
    print(f"Running: {test_name}...")
    result = subprocess.run(command, shell=True, capture_output=True, text=True)
    
    if result.returncode == 0:
        print(f"✅ {test_name} passed\n")
        passed += 1
    else:
        print(f"❌ {test_name} failed\n")
        print(result.stderr)
        failed += 1

print(f"\n📊 Results: {passed} passed, {failed} failed")

if failed == 0:
    print("🎉 All tests passed! Ready for production.")
    sys.exit(0)
else:
    print("⚠️ Some tests failed. Fix issues before deploying.")
    sys.exit(1)
```

**Run all tests:**
```bash
python run_all_tests.py
```

---

## Next Steps

1. ✅ Run quick start test (Step 1-4)
2. ✅ Run database tests (verify data persistence)
3. ✅ Run API endpoint tests (curl commands)
4. ✅ Run integration tests (end-to-end)
5. ✅ Run load tests (performance)
6. ✅ Complete readiness checklist
7. ✅ Deploy to production

---

**All tests passing? You're ready for production deployment! 🚀**
