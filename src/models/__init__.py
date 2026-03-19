"""
Fraud Detection System - Models package
Handles model loading and prediction logic
"""

import joblib
import numpy as np
import os

class FraudPredictor:
    """Handles fraud detection predictions using pre-trained model."""
    
    def __init__(self, model_path='models/fraud_model.pkl', scaler_path='models/scaler.pkl'):
        """
        Initialize the predictor with model and scaler.
        
        Args:
            model_path (str): Path to the trained model pickle file
            scaler_path (str): Path to the fitted scaler pickle file
        """
        try:
            self.model = joblib.load(model_path)
            self.scaler = joblib.load(scaler_path)
        except FileNotFoundError as e:
            raise FileNotFoundError(f"Could not load model files: {e}")
    
    def predict(self, features):
        """
        Make fraud prediction on transaction features.
        
        Args:
            features (list or np.array): Transaction features [Time, V1-V28, Amount]
        
        Returns:
            dict: Prediction result with fraud status and probabilities
        """
        try:
            # Ensure we have exactly 30 features [Time, V1-V28, Amount]
            if len(features) != 30:
                raise ValueError(f"Expected 30 features [Time, V1-V28, Amount], got {len(features)}")
            
            # Convert to numpy array if needed
            features_array = np.array(features).reshape(1, -1)
            
            # Ensure all values are valid numbers (not NaN or Inf)
            if not np.isfinite(features_array).all():
                raise ValueError("Feature values contain NaN or Inf. Please check your input data.")
            
            # Try to scale features, but use raw if scaler fails
            try:
                features_scaled = self.scaler.transform(features_array)
            except (ValueError, TypeError, AttributeError) as scale_error:
                print(f"Warning: Scaler failed, using raw features. Error: {scale_error}")
                features_scaled = features_array
            
            # Make prediction
            prediction = self.model.predict(features_scaled)[0]
            probabilities = self.model.predict_proba(features_scaled)[0]
            
            return {
                'fraud': int(prediction),
                'fraud_probability': float(probabilities[1]),
                'legitimate_probability': float(probabilities[0]),
                'status': 'Fraudulent' if prediction == 1 else 'Legitimate'
            }
        except Exception as e:
            raise ValueError(f"Prediction error: {str(e)}")
    
    def validate_features(self, features_dict):
        """
        Validate input features format.
        
        Args:
            features_dict (dict): Dictionary with Time, V1-V28 and Amount keys
            
        Returns:
            list: Validated features list in order: Time, V1-V28, Amount
        """
        features = []
        try:
            # Add Time (first feature)
            features.append(float(features_dict.get('Time', 0)))
            
            # Add V1-V28 features
            for i in range(1, 29):
                features.append(float(features_dict.get(f'V{i}', 0)))
            
            # Add Amount (last feature)
            features.append(float(features_dict.get('Amount', 0)))
            
            return features
        except (ValueError, TypeError) as e:
            raise ValueError(f"Invalid feature values: {str(e)}")
