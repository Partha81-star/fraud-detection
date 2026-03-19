# Getting Started Guide

## Prerequisites
- Python 3.8 or higher
- pip (Python package manager)
- Modern web browser

## Step-by-Step Setup

### Step 1: Extract Project
Extract the project folder to your desired location.

```bash
cd fraud-detection-system
```

### Step 2: Create Virtual Environment (Recommended)

**On Windows:**
```bash
python -m venv venv
venv\Scripts\activate
```

**On macOS/Linux:**
```bash
python3 -m venv venv
source venv/bin/activate
```

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

This installs:
- Flask - Web framework
- pandas - Data manipulation
- scikit-learn - ML algorithms
- joblib - Model persistence
- numpy - Numerical computing

### Step 4: Verify Setup

```bash
python -c "import flask, pandas, sklearn; print('All dependencies installed!')"
```

### Step 5: Run Application

```bash
python app.py
```

You should see:
```
 * Serving Flask app 'app'
 * Debug mode: on
 * Running on http://127.0.0.1:5000
```

### Step 6: Access Dashboard

Open your browser and navigate to:
```
http://localhost:5000
```

## Using the Dashboard

### Filling Transaction Data

1. **Transaction Amount**: Enter the amount in currency units
2. **Features (V1-V28)**: Enter the PCA-transformed feature values
   - Leave as 0 if unknown
   - Use realistic values for better predictions

### Interpreting Results

- **Fraud Probability**: Red bar showing likelihood of fraud (0-100%)
- **Legitimate Probability**: Green bar showing likelihood of legitimate (0-100%)
- **Status**: Clear indicator whether transaction is flagged as fraud or legitimate

### Example Transaction

Here's a sample legitimate transaction you can test:

**Amount**: 149.62

```
V1: -1.360     V8: -0.340     V15: -0.311    V22: -0.018
V2: -0.073     V9: 0.462      V16: 1.468     V23: 0.278
V3: 2.536      V10: 0.240     V17: -0.470    V24: -0.110
V4: 3.418      V11: 0.099     V18: 0.208     V25: 0.067
V5: -0.708     V12: -0.510    V19: 0.026     V26: 0.129
V6: -0.775     V13: -0.619    V20: 0.404     V27: -0.189
V7: -0.614     V14: -0.991    V21: 0.251     V28: -0.021
```

## Troubleshooting

### Issue: Model files not found

**Error**: `FileNotFoundError: Could not load model files`

**Solution**:
- Ensure `fraud_model.pkl` and `scaler.pkl` are in the `models/` folder
- Verify file names exactly match (case-sensitive on Linux/macOS)

### Issue: Port 5000 already in use

**Error**: `OSError: [WinError 10048] Only one usage of each socket address is permitted`

**Solution**:
```bash
# Find process using port 5000 (Windows)
netstat -ano | findstr :5000

# Kill the process (replace PID with actual process ID)
taskkill /PID <PID> /F

# Or run Flask on different port
python app.py  # Will run on 5000
# Edit app.py line to change port
```

### Issue: Dependencies installation fails

**Error**: `ERROR: Could not find a version that satisfies the requirement`

**Solution**:
```bash
# Upgrade pip
python -m pip install --upgrade pip

# Try installing again
pip install -r requirements.txt

# Or install individually
pip install Flask==2.3.2
pip install pandas==1.5.3
pip install scikit-learn==1.2.2
pip install joblib==1.2.0
pip install numpy==1.24.3
```

### Issue: Import errors

**Error**: `ModuleNotFoundError: No module named 'flask'`

**Solution**:
- Ensure virtual environment is activated
- Verify dependencies are installed: `pip list`
- Reinstall dependencies: `pip install -r requirements.txt --force-reinstall`

## Next Steps

1. **Explore API**: Check `docs/API_DOCUMENTATION.md` for API endpoints
2. **Understand Architecture**: Read `docs/ARCHITECTURE.md` for system design
3. **Test API**: Use cURL or Python requests to test endpoints
4. **Customize**: Modify configuration in `config.py` as needed
5. **Deploy**: Follow deployment guide for production setup

## Project Structure

```
fraud-detection-system/
├── app.py                  # Main application (run this)
├── config.py               # Configuration
├── requirements.txt        # Dependencies (install from this)
├── src/                    # Application code
├── templates/              # Web pages
├── models/                 # ML models (must have pkl files here)
├── data/                   # Data files
├── docs/                   # Documentation
└── README.md              # Full documentation
```

## Running in Background

### Windows
```bash
start python app.py
```

### macOS/Linux
```bash
python app.py &
```

### With output logging
```bash
python app.py > fraud_detection.log 2>&1 &
```

## Development Tips

1. **Enable Debug Mode**: Already enabled in development
   - Auto-reloads on code changes
   - Better error messages
   - Interactive debugger

2. **Code Structure**:
   - Models: `src/models/__init__.py` (FraudPredictor)
   - Routes: `src/routes/__init__.py` (API endpoints)
   - Config: `config.py` (settings)

3. **Testing Locally**:
   - Use the web dashboard
   - Use cURL for API testing
   - Use Python requests library

## Common Commands

```bash
# Run the app
python app.py

# Run with specific port
python app.py --port 8080  # (if modified in code)

# Check installed packages
pip list

# Update dependencies
pip install --upgrade -r requirements.txt

# Deactivate virtual environment
deactivate
```

## Performance

- **Prediction Speed**: 5-10ms per transaction
- **Browser Load Time**: <1 second
- **Model Load Time**: ~500ms on startup

## Support

For issues or questions:
1. Check documentation in `docs/` folder
2. Verify all requirements are met
3. Check file paths and permissions
4. Review error messages carefully

---

**Next**: Read [README.md](../README.md) for complete documentation

**Last Updated**: March 2026
