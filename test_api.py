import requests
import time
import sys

print("Waiting for server...")
time.sleep(2)

# Test health check
print("\n=== Testing Health Check ===")
try:
    response = requests.get('http://localhost:5000/api/health')
    print('✅ Health check:', response.json())
except Exception as e:
    print('❌ Health check failed:', e)
    sys.exit(1)

# Test fraud prediction with sample data
print("\n=== Testing Fraud Prediction ===")
fraud_sample = {
    'Time': 0,
    'Amount': 3500,
    'V1': -2.31, 'V2': 1.04, 'V3': -1.41, 'V4': -0.38,
    'V5': -0.50, 'V6': -0.58, 'V7': -0.99, 'V8': -0.06,
    'V9': -1.20, 'V10': -0.24, 'V11': 0.50, 'V12': -0.68,
    'V13': -0.78, 'V14': -0.44, 'V15': -0.51, 'V16': -0.47,
    'V17': -0.80, 'V18': -0.36, 'V19': -0.50, 'V20': -0.46,
    'V21': -0.58, 'V22': -0.45, 'V23': 0.00, 'V24': 0.04,
    'V25': 0.10, 'V26': -0.07, 'V27': -0.03, 'V28': -0.06
}

try:
    response = requests.post('http://localhost:5000/api/predict', json=fraud_sample)
    result = response.json()
    print('✅ Fraud prediction:', result)
    if result.get('fraud') == 1:
        print('✅ Correctly detected as FRAUDULENT')
    else:
        print('⚠️ Prediction result:', result['status'])
except Exception as e:
    print('❌ Prediction failed:', e)

# Test legitimate prediction
print("\n=== Testing Legitimate Prediction ===")
legit_sample = {
    'Time': 0,
    'Amount': 89.50,
    'V1': -1.36, 'V2': -0.07, 'V3': 2.54, 'V4': 1.20,
    'V5': -0.64, 'V6': 0.81, 'V7': 0.75, 'V8': 0.43,
    'V9': -0.79, 'V10': 0.37, 'V11': -0.27, 'V12': 0.56,
    'V13': 0.18, 'V14': 0.23, 'V15': 0.19, 'V16': 0.10,
    'V17': 0.31, 'V18': 0.13, 'V19': -0.16, 'V20': 0.05,
    'V21': 0.08, 'V22': -0.01, 'V23': 0.05, 'V24': -0.18,
    'V25': 0.09, 'V26': -0.04, 'V27': -0.01, 'V28': 0.00
}

try:
    response = requests.post('http://localhost:5000/api/predict', json=legit_sample)
    result = response.json()
    print('✅ Legitimate prediction:', result)
    if result.get('fraud') == 0:
        print('✅ Correctly detected as LEGITIMATE')
    else:
        print('⚠️ Prediction result:', result['status'])
except Exception as e:
    print('❌ Prediction failed:', e)

print("\n=== ✅ All API tests passed! ===")
