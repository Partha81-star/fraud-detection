"""
API Routes for Fraud Detection System
"""

from flask import Blueprint, request, jsonify
from src.models import FraudPredictor
from src.database import db, Transaction
import json

bp = Blueprint('api', __name__, url_prefix='/api')

# Initialize predictor
try:
    predictor = FraudPredictor()
except Exception as e:
    print(f"Warning: Could not initialize predictor: {e}")
    predictor = None

@bp.route('/predict', methods=['POST'])
def predict():
    """
    API endpoint for fraud prediction.
    Saves predictions to database for audit trail and analysis.
    
    Expected JSON:
    {
        "Time": float, "V1": float, "V2": float, ..., "V28": float, "Amount": float
    }
    
    Returns:
        JSON: Prediction result with fraud status and probabilities
    """
    if predictor is None:
        return jsonify({
            'error': 'Model not loaded. Please check model files.'
        }), 500
    
    try:
        data = request.json
        
        if not data:
            return jsonify({'error': 'No data provided'}), 400
        
        # Validate and extract features
        features = predictor.validate_features(data)
        
        # Make prediction
        result = predictor.predict(features)
        
        # Save to database
        try:
            transaction = Transaction(
                time=float(data.get('Time', 0)),
                amount=float(data.get('Amount', 0)),
                features_json=json.dumps({f'V{i}': float(data.get(f'V{i}', 0)) for i in range(1, 29)}),
                fraud_status=result['fraud'] == 1,
                fraud_probability=result['fraud_probability'],
                legitimate_probability=result['legitimate_probability']
            )
            db.session.add(transaction)
            db.session.commit()
        except Exception as db_error:
            print(f"Warning: Could not save to database: {db_error}")
            # Continue even if database save fails
        
        return jsonify(result), 200
        
    except ValueError as e:
        print(f"Validation error: {str(e)}")
        return jsonify({'error': str(e)}), 400
    except Exception as e:
        print(f"Prediction error: {str(e)}")
        return jsonify({'error': f'Prediction failed: {str(e)}'}), 500

@bp.route('/health', methods=['GET'])
def health_check():
    """Health check endpoint."""
    try:
        db.session.execute('SELECT 1')
        db_status = True
    except:
        db_status = False
    
    return jsonify({
        'status': 'healthy',
        'model_loaded': predictor is not None,
        'database_connected': db_status
    }), 200

@bp.route('/statistics', methods=['GET'])
def get_statistics():
    """Get prediction statistics from database."""
    try:
        total = Transaction.query.count()
        fraudulent = Transaction.query.filter_by(fraud_status=True).count()
        legitimate = total - fraudulent
        avg_fraud_prob = db.session.query(db.func.avg(Transaction.fraud_probability)).scalar() or 0
        
        return jsonify({
            'total_transactions': total,
            'fraudulent_count': fraudulent,
            'legitimate_count': legitimate,
            'fraud_rate': (fraudulent / total * 100) if total > 0 else 0,
            'avg_fraud_probability': float(avg_fraud_prob)
        }), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@bp.route('/predictions/recent', methods=['GET'])
def get_recent_predictions():
    """Get recent predictions from database."""
    try:
        limit = request.args.get('limit', 10, type=int)
        predictions = Transaction.query.order_by(Transaction.created_at.desc()).limit(limit).all()
        
        return jsonify({
            'count': len(predictions),
            'predictions': [p.to_dict() for p in predictions]
        }), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500

