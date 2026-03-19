# System Architecture - Fraud Detection System

## High-Level Overview

```
┌─────────────────┐
│   Web Browser   │
│   (Dashboard)   │
└────────┬────────┘
         │ HTTP/AJAX
         ▼
┌─────────────────────┐
│   Flask Server      │
│   (Port 5000)       │
└────────┬────────────┘
         │
   ┌─────┴─────────────────┐
   │                       │
   ▼                       ▼
┌────────────────┐   ┌──────────────────┐
│ Frontend Route │   │  API Routes      │
│ (/)            │   │ (/api/...)       │
│ - index.html   │   │ - /predict       │
│ - templates    │   │ - /health        │
└────────────────┘   └─────────┬────────┘
                               │
                        ┌──────▼──────────┐
                        │ FraudPredictor  │
                        │ (ML Logic)      │
                        └─────────┬───────┘
                                  │
                        ┌─────────┴──────────────┐
                        │                        │
                        ▼                        ▼
                   ┌──────────┐            ┌──────────┐
                   │ ML Model │            │  Scaler  │
                   │ (PKL)    │            │  (PKL)   │
                   └──────────┘            └──────────┘
```

## Component Breakdown

### 1. Frontend Layer
- **index.html**: Single-page dashboard application
- **Features**:
  - Transaction data input form
  - Real-time prediction results
  - Probability visualization
  - Responsive design

### 2. Backend Layer
- **Flask Application** (`app.py`)
  - Application factory pattern
  - Blueprint registration
  - Error handling
  - Static/template routing

### 3. API Layer
- **Routes** (`src/routes/`)
  - `POST /api/predict` - Make fraud predictions
  - `GET /api/health` - System health check
  - RESTful design
  - JSON request/response

### 4. Business Logic Layer
- **FraudPredictor** (`src/models/`)
  - Model loading
  - Feature validation
  - Predictions
  - Probability calculations
  - Error handling

### 5. Model Layer
- **Pre-trained Models**:
  - `fraud_model.pkl`: Trained classification model
  - `scaler.pkl`: Feature scaling transformer
  - Used with scikit-learn

## Data Flow

### Request → Prediction Flow

```
1. User Input (Frontend)
   ↓
2. JavaScript Form Submission
   ↓
3. HTTP POST /api/predict
   ├─ Headers: Content-Type: application/json
   └─ Body: Transaction features
   ↓
4. Flask Route Handler
   ├─ Receive JSON data
   └─ Pass to FraudPredictor
   ↓
5. FraudPredictor.predict()
   ├─ Validate features
   ├─ Reshape data
   ├─ Scale features (using scaler.pkl)
   └─ Generate prediction
   ↓
6. ML Model Inference
   ├─ Load fraud_model.pkl
   ├─ Process scaled features
   ├─ Return prediction (0/1)
   └─ Return probabilities
   ↓
7. Response Formatting
   ├─ Format as JSON
   ├─ Include probabilities
   └─ Include status message
   ↓
8. HTTP 200 Response
   ├─ JSON with prediction
   └─ Probabilities
   ↓
9. Frontend Processing
   ├─ Parse JSON response
   ├─ Update UI
   └─ Display results
```

## Directory Structure

```
fraud-detection-system/
│
├── Root Configuration Files
│   ├── app.py                      # Main Flask app (factory pattern)
│   ├── config.py                   # Configuration classes
│   ├── requirements.txt            # Python dependencies
│   ├── .env.example               # Environment template
│   ├── .gitignore                 # Git ignore rules
│   └── README.md                  # Project documentation
│
├── src/                            # Application source code
│   ├── __init__.py                # Package init
│   ├── models/                    # ML model handling
│   │   ├── __init__.py           # FraudPredictor class
│   │   └── (predictor logic)
│   └── routes/                    # API routes
│       ├── __init__.py           # Blueprint definition
│       └── api.py                # Route implementations
│
├── templates/                      # HTML Templates
│   └── index.html                 # Dashboard UI
│
├── static/                         # Static assets
│   ├── css/                       # CSS files (future)
│   ├── js/                        # JavaScript files (future)
│   └── img/                       # Images (future)
│
├── models/                         # Pre-trained ML models
│   ├── fraud_model.pkl            # Trained classifier
│   └── scaler.pkl                 # Feature scaler
│
├── data/                           # Data directory
│   └── creditcard (1).csv         # Training dataset
│
└── docs/                           # Documentation
    ├── API_DOCUMENTATION.md       # API reference
    ├── ARCHITECTURE.md            # This file
    └── (other docs)
```

## Configuration Management

### Config Hierarchy
```
1. config.py (Base settings)
   ├── Config (base class)
   ├── DevelopmentConfig (dev settings)
   └── ProductionConfig (prod settings)

2. .env file (Environment overrides)
   └── SECRET_KEY, FLASK_ENV, etc.

3. app.py (Load config in factory)
   └── create_app(config=DevelopmentConfig())
```

## Security Architecture

### Current Implementation
- ✓ Input validation
- ✓ Error handling
- ✓ Modular structure

### Recommended for Production
- [ ] API authentication (API keys/JWT)
- [ ] HTTPS/TLS encryption
- [ ] Rate limiting
- [ ] CORS configuration
- [ ] SQL injection prevention (if DB added)
- [ ] CSRF protection
- [ ] Logging & monitoring
- [ ] Input sanitization

## Scalability Considerations

### Current Setup (Development)
- Single Flask instance
- In-memory model loading
- Good for development/testing

### Production Scaling Options
1. **Horizontal Scaling**
   - Multiple Flask instances
   - Load balancer (Nginx, HAProxy)
   - Shared model cache

2. **Containerization**
   - Docker containerization
   - Kubernetes orchestration
   - Auto-scaling based on load

3. **Caching**
   - Redis for result caching
   - Model caching in memory
   - Feature preprocessing cache

4. **Database Integration**
   - Store predictions in DB
   - Track model performance
   - User analytics

## Performance Profile

### Resource Usage
- **Memory**: ~200MB (model + scaler)
- **CPU**: Low usage during prediction
- **Latency**: 5-10ms per prediction

### Throughput
- Single instance: 100-200 req/sec
- Scalable to 1000+ req/sec with horizontal scaling

## Monitoring & Logging

### Recommended Additions
- Application logging (Python logging module)
- Error tracking (Sentry)
- Performance monitoring (Prometheus)
- Dashboards (Grafana)

### KPIs to Monitor
- Prediction latency
- Request volume
- Model accuracy
- Error rates
- API uptime

## Deployment Architecture

### Development
```
Developer Machine
  └── Flask app.py (debug=True)
      └── Direct browser access
```

### Production (Recommended)
```
Internet
  ├── HTTPS Termination
  ├── Load Balancer (Nginx)
  ├── Flask Instance 1
  ├── Flask Instance 2
  ├── Flask Instance 3
  ├── Redis Cache
  └── PostgreSQL Database
```

## Future Enhancements

1. **Database Integration**
   - Store transaction history
   - Track predictions
   - Store feedback for model improvement

2. **Advanced Features**
   - Batch prediction endpoint
   - Prediction history API
   - Model versioning
   - A/B testing framework

3. **ML Improvements**
   - Model retraining pipeline
   - Feature importance visualization
   - Explainability (LIME/SHAP)
   - Anomaly detection

4. **DevOps**
   - CI/CD pipeline
   - Automated testing
   - Docker deployment
   - Blue-green deployment

---

**Version**: 1.0.0  
**Last Updated**: March 2026
