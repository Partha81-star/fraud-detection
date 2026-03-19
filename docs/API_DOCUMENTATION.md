# API Documentation - Fraud Detection System

## Overview
This document provides detailed API reference for the Financial Fraud Detection System.

## Base URL
```
http://localhost:5000/api
```

## Content-Type
All requests and responses use `application/json`

---

## Endpoints

### 1. Predict Transaction Fraud

**Endpoint**: `POST /api/predict`

**Purpose**: Analyze a transaction and predict whether it's fraudulent

#### Request

**Headers**:
```
Content-Type: application/json
```

**Body Parameters**:

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| V1 | float | Yes | PCA Feature 1 |
| V2 | float | Yes | PCA Feature 2 |
| ... | float | Yes | ... |
| V28 | float | Yes | PCA Feature 28 |
| Amount | float | Yes | Transaction amount |

**Example Request**:
```json
{
  "V1": -1.359807,
  "V2": -0.072781,
  "V3": 2.536347,
  "V4": 3.418291,
  "V5": -0.707737,
  "V6": -0.775463,
  "V7": -0.614010,
  "V8": -0.340164,
  "V9": 0.462388,
  "V10": 0.239599,
  "V11": 0.098698,
  "V12": -0.509595,
  "V13": -0.618807,
  "V14": -0.991390,
  "V15": -0.311169,
  "V16": 1.468360,
  "V17": -0.470401,
  "V18": 0.207971,
  "V19": 0.025791,
  "V20": 0.403993,
  "V21": 0.251412,
  "V22": -0.018307,
  "V23": 0.277838,
  "V24": -0.110474,
  "V25": 0.066928,
  "V26": 0.128539,
  "V27": -0.189115,
  "V28": -0.021053,
  "Amount": 149.62
}
```

#### Response

**Success Response (200 OK)**:
```json
{
  "fraud": 0,
  "fraud_probability": 0.05234823,
  "legitimate_probability": 0.94765177,
  "status": "Legitimate"
}
```

**Response Fields**:

| Field | Type | Description |
|-------|------|-------------|
| fraud | int | 0 = Legitimate, 1 = Fraudulent |
| fraud_probability | float | Probability of fraud (0.0-1.0) |
| legitimate_probability | float | Probability of legitimate (0.0-1.0) |
| status | string | "Fraudulent" or "Legitimate" |

**Error Response (400 Bad Request)**:
```json
{
  "error": "Invalid feature values: could not convert string to float"
}
```

**Error Response (500 Internal Server Error)**:
```json
{
  "error": "Prediction failed: Model not initialized"
}
```

#### Status Codes

| Code | Description |
|------|-------------|
| 200 | Successful prediction |
| 400 | Invalid request format or missing required fields |
| 500 | Server error or model not loaded |

---

### 2. Health Check

**Endpoint**: `GET /api/health`

**Purpose**: Check if the API and model are operational

#### Request

**Headers**: None required

#### Response

**Success Response (200 OK)**:
```json
{
  "status": "healthy",
  "model_loaded": true
}
```

**Response Fields**:

| Field | Type | Description |
|-------|------|-------------|
| status | string | "healthy" if operational |
| model_loaded | boolean | true if model is loaded |

---

## Examples

### Using cURL

**Example 1: Legitimate Transaction**
```bash
curl -X POST http://localhost:5000/api/predict \
  -H "Content-Type: application/json" \
  -d '{
    "V1": -1.359807, "V2": -0.072781, "V3": 2.536347,
    "V4": 3.418291, "V5": -0.707737, "V6": -0.775463,
    "V7": -0.614010, "V8": -0.340164, "V9": 0.462388,
    "V10": 0.239599, "V11": 0.098698, "V12": -0.509595,
    "V13": -0.618807, "V14": -0.991390, "V15": -0.311169,
    "V16": 1.468360, "V17": -0.470401, "V18": 0.207971,
    "V19": 0.025791, "V20": 0.403993, "V21": 0.251412,
    "V22": -0.018307, "V23": 0.277838, "V24": -0.110474,
    "V25": 0.066928, "V26": 0.128539, "V27": -0.189115,
    "V28": -0.021053, "Amount": 149.62
  }'
```

### Using Python

```python
import requests
import json

# Transaction data
transaction = {
    "V1": -1.359807, "V2": -0.072781, "V3": 2.536347,
    "V4": 3.418291, "V5": -0.707737, "V6": -0.775463,
    "V7": -0.614010, "V8": -0.340164, "V9": 0.462388,
    "V10": 0.239599, "V11": 0.098698, "V12": -0.509595,
    "V13": -0.618807, "V14": -0.991390, "V15": -0.311169,
    "V16": 1.468360, "V17": -0.470401, "V18": 0.207971,
    "V19": 0.025791, "V20": 0.403993, "V21": 0.251412,
    "V22": -0.018307, "V23": 0.277838, "V24": -0.110474,
    "V25": 0.066928, "V26": 0.128539, "V27": -0.189115,
    "V28": -0.021053, "Amount": 149.62
}

# Make request
response = requests.post(
    'http://localhost:5000/api/predict',
    json=transaction,
    headers={'Content-Type': 'application/json'}
)

# Handle response
if response.status_code == 200:
    result = response.json()
    print(f"Prediction: {result['status']}")
    print(f"Fraud Probability: {result['fraud_probability']:.2%}")
else:
    print(f"Error: {response.json()['error']}")
```

### Using JavaScript/Node.js

```javascript
const transaction = {
  V1: -1.359807, V2: -0.072781, V3: 2.536347,
  // ... other features ...
  Amount: 149.62
};

fetch('http://localhost:5000/api/predict', {
  method: 'POST',
  headers: {
    'Content-Type': 'application/json',
  },
  body: JSON.stringify(transaction)
})
.then(response => response.json())
.then(data => {
  console.log(`Status: ${data.status}`);
  console.log(`Fraud Probability: ${(data.fraud_probability * 100).toFixed(2)}%`);
})
.catch(error => console.error('Error:', error));
```

---

## Error Handling

### Common Error Scenarios

**Missing Required Fields**
```json
{
  "error": "Invalid feature values: could not convert string to float"
}
```

**Model Not Loaded**
```json
{
  "error": "Model not loaded. Please check model files."
}
```

**Invalid JSON**
```json
{
  "error": "No data provided"
}
```

---

## Rate Limiting

Currently no rate limiting is implemented. For production, consider implementing:
- Per-IP rate limits
- Per-API-key rate limits
- Throttling mechanisms

---

## Authentication

Current implementation has no authentication. For production deployment:
- Implement API key authentication
- Use OAuth 2.0
- Implement JWT tokens
- Use HTTPS only

---

## Performance Metrics

- **Average Response Time**: 5-10ms
- **Throughput**: 100-200 requests/second (single instance)
- **Model Load Time**: 500ms on startup
- **Prediction Latency**: 1-2ms per transaction

---

## Version History

| Version | Date | Changes |
|---------|------|---------|
| 1.0.0 | March 2026 | Initial release |

---

**Last Updated**: March 2026
