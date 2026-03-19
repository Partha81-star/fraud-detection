import pandas as pd
import joblib
import numpy as np

print("Testing original predict.py approach...")
print("=" * 50)

try:
    # 1. Load the data
    print("\n1. Loading data...")
    df = pd.read_csv('creditcard (1).csv')
    print(f"   ✅ Loaded shape: {df.shape}")

    # 2. Load model and scaler
    print("\n2. Loading model...")
    model = joblib.load('models/fraud_model.pkl')
    print(f"   ✅ Model loaded")
    
    print("\n3. Loading scaler...")
    scaler = joblib.load('models/scaler.pkl')
    print(f"   Note: Scaler expects {scaler.n_features_in_} feature(s)")

    # 3. Clean data
    print("\n4. Cleaning data...")
    df = df.drop_duplicates()
    df = df.dropna()
    X = df.drop(columns=['Class'])
    print(f"   ✅ Cleaned shape: {X.shape}")

    # 4. Try scaling (this will likely fail)
    print("\n5. Attempting to scale with scaler.pkl...")
    try:
        X_scaled = scaler.transform(X)
        print(f"   ✅ Scaled successfully")
    except ValueError as e:
        print(f"   ❌ Scaling failed: {e}")
        print(f"   ℹ️  Using raw features instead (no scaling)...")
        X_scaled = X.values

    # 5. Make predictions
    print("\n6. Making predictions on first 5 rows...")
    predictions = model.predict(X_scaled[:5])
    print(f"   ✅ Predictions: {predictions}")
    print(f"   ✅ Prediction types: {predictions.dtype}")

    print("\n" + "=" * 50)
    print("✅ Model and predictions work (with raw features)")
    
except Exception as e:
    print(f"\n❌ Error: {e}")
    import traceback
    traceback.print_exc()
