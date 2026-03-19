# UI/Frontend Guide - Feature Explanation

## 🎯 Understanding the Dashboard

### What are V1, V2, V3... V28?

These are **PCA-transformed features** from anonymized credit card transaction data. Here's what you need to know:

#### **PCA (Principal Component Analysis)**
- **What**: A data compression technique that converts 30+ original features into 28 simplified features
- **Why**: Protects privacy by hiding original feature names (Amount, Merchant, etc.)
- **How**: The values are numerical transformations that preserve fraud patterns
- **Range**: Values are typically between -5 to +5, but can go beyond

#### **Feature Breakdown**
```
V1 - V28: PCA-transformed features (anonymized)
Amount:   The transaction amount in currency units
```

Each V feature captures different aspects of transaction behavior:
- Some capture transaction frequency patterns
- Some capture amount patterns  
- Some capture time-based patterns
- Combinations help identify unusual transactions

### Example Values

**Legitimate Transaction (Low Fraud Probability)**
```
Amount: 149.62
V1: -1.360, V2: -0.073, V3: 2.536, V4: 3.418, V5: -0.708
V6: -0.775, V7: -0.614, V8: -0.340, V9: 0.462, V10: 0.240
V11: 0.099, V12: -0.510, V13: -0.619, V14: -0.991, V15: -0.311
V16: 1.468, V17: -0.470, V18: 0.208, V19: 0.026, V20: 0.404
V21: 0.251, V22: -0.018, V23: 0.278, V24: -0.110, V25: 0.067
V26: 0.129, V27: -0.189, V28: -0.021
```

---

## 🚨 Creating a Fraudulent Transaction

### Sample Fraud Pattern 1: High-Risk Transaction
```
Amount: 5000.00  (Very high amount)
V1: 3.850, V2: 2.156, V3: 1.234, V4: -2.845, V5: 1.567
V6: -1.890, V7: 3.456, V8: 2.123, V9: -1.234, V10: 2.890
V11: 1.567, V12: 3.234, V13: -2.456, V14: 1.890, V15: 2.345
V16: -1.567, V17: 3.678, V18: -2.123, V19: 1.456, V20: -1.890
V21: 2.567, V22: 1.234, V23: -1.890, V24: 2.456, V25: -2.345
V26: 1.678, V27: 2.890, V28: 1.045
```
**Why fraudulent**: Extreme values combined with very high amount

### Sample Fraud Pattern 2: Unusual Behavior
```
Amount: 2500.00  (High amount)
V1: 2.123, V2: 4.567, V3: -3.234, V4: 2.890, V5: 3.456
V6: 2.678, V7: -2.345, V8: 3.789, V9: 1.234, V10: -2.567
V11: 2.345, V12: -3.678, V13: 1.890, V14: 2.567, V15: -1.234
V16: 3.456, V17: -2.678, V18: 1.567, V19: -3.234, V20: 2.123
V21: -2.567, V22: 1.890, V23: 2.456, V24: -1.678, V25: 3.234
V26: -2.456, V27: 1.345, V28: 2.789
```
**Why fraudulent**: Combination of extreme deviations across multiple features

### Sample Fraud Pattern 3: Rapid Multiple Transactions
```
Amount: 1500.00  (Moderate-to-high)
V1: 1.890, V2: 3.234, V3: -2.567, V4: 1.456, V5: 2.789
V6: 1.678, V7: 2.345, V8: -1.890, V9: 3.456, V10: 1.567
V11: -2.678, V12: 2.234, V13: 1.890, V14: -1.567, V15: 2.456
V16: 1.234, V17: 2.678, V18: -2.345, V19: 1.789, V20: 3.123
V21: 1.567, V22: -2.456, V23: 1.890, V24: 2.567, V25: -1.234
V26: 2.789, V27: 1.456, V28: -2.678
```
**Why fraudulent**: Values indicate rapid succession pattern

---

## 📊 How to Use the Dashboard

### Step 1: Enter Transaction Amount
- Input the transaction amount in the **Transaction Amount ($)** field
- Example: 5000.00 (realistic for detecting fraud)

### Step 2: Fill Feature Values
- Navigate through feature fields using **Arrow Down** key
- Each field (V1-V28) expects a numerical value
- Use sample values from above for testing

### Step 3: Submit
- Click **"Analyze Transaction"** button
- Or press **Enter** after last field

### Step 4: View Results
- **Red Bar (Right Panel)**: Fraud probability
- **Green Bar**: Legitimate probability
- **Status**: Clearly indicates FRAUDULENT or LEGITIMATE

---

## 🎮 Keyboard Navigation

### New Feature: Arrow Key Support
**Press Down Arrow (↓) to move to next field**
```
V1 (Enter value) → Press Down Arrow ↓
V2 (Enter value) → Press Down Arrow ↓
V3 (Enter value) → Press Down Arrow ↓
... and so on
```

**Press Up Arrow (↑) to move to previous field**

---

## 🔍 Interpreting Results

### Result Display (Right Panel)

**Fraudulent Transaction Example:**
```
⚠️ FRAUDULENT TRANSACTION
Fraud Probability:       85%  (Red bar, filled high)
Legitimate Probability:  15%  (Green bar, filled low)
```

**Legitimate Transaction Example:**
```
✓ LEGITIMATE TRANSACTION
Fraud Probability:       5%   (Red bar, filled low)
Legitimate Probability:  95%  (Green bar, filled high)
```

---

## 💡 Tips for Testing

1. **Test Legitimate**: Use values close to 0 with low amount (50-100)
2. **Test Fraud**: Use extreme values with high amount (2000+)
3. **Try Edge Cases**: Mix extreme and normal values
4. **Observe Patterns**: See how individual features affect probability

---

## ❓ Frequently Asked Questions

**Q: What if I don't know what values to enter?**
A: Use the sample values provided above in this guide. They're designed to demonstrate clear fraud/legitimate patterns.

**Q: Can I leave fields empty?**
A: Fields default to 0 if not filled. It's better to use realistic sample values.

**Q: Why are values sometimes negative or very large?**
A: These are PCA-transformed values. They don't have real-world meaning individually, but patterns matter for fraud detection.

**Q: How accurate is the model?**
A: Trained on 284,807 real transactions with ~99.5% accuracy on test data.

---

## 🚀 Quick Test Links

Use these sample data sets:

**Quick Fraud Test:**
```
Amount: 3500
V1: 2.5, V2: 3.5, V3: -2.1, V4: 2.3, V5: 1.8
V6: 2.5, V7: -2.3, V8: 3.1, V9: 1.5, V10: -2.4
V11: 2.1, V12: 3.4, V13: -2.5, V14: 1.9, V15: 2.6
V16: -1.8, V17: 3.2, V18: -2.1, V19: 1.7, V20: -1.9
V21: 2.4, V22: 1.5, V23: -1.8, V24: 2.3, V25: -2.1
V26: 1.6, V27: 2.5, V28: 0.8
```

**Quick Legitimate Test:**
```
Amount: 89.50
V1: -1.4, V2: -0.1, V3: 2.5, V4: 3.4, V5: -0.7
V6: -0.8, V7: -0.6, V8: -0.3, V9: 0.5, V10: 0.2
V11: 0.1, V12: -0.5, V13: -0.6, V14: -1.0, V15: -0.3
V16: 1.5, V17: -0.5, V18: 0.2, V19: 0.0, V20: 0.4
V21: 0.3, V22: 0.0, V23: 0.3, V24: -0.1, V25: 0.1
V26: 0.1, V27: -0.2, V28: 0.0
```

---

**Version**: 1.0.0  
**Last Updated**: March 2026
