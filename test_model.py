import time
time.sleep(2)

# Try to load and test the model directly
from src.models import FraudPredictor

try:
    predictor = FraudPredictor()
    print("✅ Models loaded successfully!")
    
    # Test data
    data = {
        'Amount': '3500',
        'V1': '2.5', 'V2': '3.5', 'V3': '-2.1', 'V4': '2.3', 'V5': '1.8',
        'V6': '2.5', 'V7': '-2.3', 'V8': '3.1', 'V9': '1.5', 'V10': '-2.4',
        'V11': '2.1', 'V12': '3.4', 'V13': '-2.5', 'V14': '1.9', 'V15': '2.6',
        'V16': '-1.8', 'V17': '3.2', 'V18': '-2.1', 'V19': '1.7', 'V20': '-1.9',
        'V21': '2.4', 'V22': '1.5', 'V23': '-1.8', 'V24': '2.3', 'V25': '-2.1',
        'V26': '1.6', 'V27': '2.5', 'V28': '0.8'
    }
    
    # Validate and predict
    features = predictor.validate_features(data)
    print("✅ Features validated!")
    
    result = predictor.predict(features)
    print("✅ Prediction successful!")
    print(f"\nResult: {result}")
    
except Exception as e:
    print(f"❌ Error: {e}")
    import traceback
    traceback.print_exc()
