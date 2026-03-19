"""
Database models for Fraud Detection System
Stores transaction predictions and analysis history
"""

from flask_sqlalchemy import SQLAlchemy
from datetime import datetime
import json

db = SQLAlchemy()

class Transaction(db.Model):
    """Transaction prediction record"""
    __tablename__ = 'transactions'
    
    id = db.Column(db.Integer, primary_key=True)
    time = db.Column(db.Float, nullable=False)
    amount = db.Column(db.Float, nullable=False)
    
    # PCA Features (V1-V28)
    features_json = db.Column(db.Text, nullable=False)
    
    # Prediction results
    fraud_status = db.Column(db.Boolean, nullable=False)
    fraud_probability = db.Column(db.Float, nullable=False)
    legitimate_probability = db.Column(db.Float, nullable=False)
    
    # Metadata
    created_at = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    def __repr__(self):
        return f'<Transaction {self.id}: {self.fraud_status}>'
    
    def to_dict(self):
        """Convert to dictionary"""
        return {
            'id': self.id,
            'time': self.time,
            'amount': self.amount,
            'features': json.loads(self.features_json),
            'fraud_status': self.fraud_status,
            'fraud_probability': self.fraud_probability,
            'legitimate_probability': self.legitimate_probability,
            'created_at': self.created_at.isoformat(),
            'updated_at': self.updated_at.isoformat()
        }

class TransactionStatistics(db.Model):
    """Daily statistics for fraud detection"""
    __tablename__ = 'transaction_statistics'
    
    id = db.Column(db.Integer, primary_key=True)
    date = db.Column(db.Date, nullable=False, unique=True)
    
    total_transactions = db.Column(db.Integer, default=0)
    fraudulent_count = db.Column(db.Integer, default=0)
    legitimate_count = db.Column(db.Integer, default=0)
    
    avg_fraud_probability = db.Column(db.Float, default=0.0)
    total_amount_analyzed = db.Column(db.Float, default=0.0)
    
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    def __repr__(self):
        return f'<TransactionStatistics {self.date}>'
    
    def to_dict(self):
        """Convert to dictionary"""
        return {
            'date': str(self.date),
            'total_transactions': self.total_transactions,
            'fraudulent_count': self.fraudulent_count,
            'legitimate_count': self.legitimate_count,
            'fraud_rate': (self.fraudulent_count / self.total_transactions * 100) if self.total_transactions > 0 else 0,
            'avg_fraud_probability': self.avg_fraud_probability,
            'total_amount_analyzed': self.total_amount_analyzed
        }
