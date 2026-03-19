import pandas as pd
import joblib

print("Loading CSV data...")
df = pd.read_csv('creditcard (1).csv')
print(f"CSV shape: {df.shape}")
print(f"Columns: {list(df.columns)}")

print("\nLoading scaler...")
scaler = joblib.load('models/scaler.pkl')
print(f"Scaler: {scaler}")
print(f"Scaler n_features_in_: {scaler.n_features_in_}")

print("\nPreparing data...")
df_clean = df.drop_duplicates()
df_clean = df_clean.dropna()
X = df_clean.drop(columns=['Class'])
print(f"X shape: {X.shape}")
print(f"X columns: {list(X.columns)}")

print("\nTesting scaler on CSV data...")
try:
    X_scaled = scaler.transform(X)
    print(f"✅ Scaler works! X_scaled shape: {X_scaled.shape}")
    
    # Test model prediction
    model = joblib.load('models/fraud_model.pkl')
    predictions = model.predict(X_scaled[:10])
    print(f"✅ Predictions work! Sample predictions: {predictions}")
    
except Exception as e:
    print(f"❌ Error: {e}")
    import traceback
    traceback.print_exc()
