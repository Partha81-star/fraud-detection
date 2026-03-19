# Quick Reference - V1-V28 Features & Fraud Examples

## 📊 What are V1-V28?

**V1 to V28** are **encrypted/anonymized features** created using **PCA (Principal Component Analysis)** from original credit card transaction data.

### Key Points:
- 📌 **Original data** had 30+ features (merchant type, location, time, amount patterns, etc.)
- 🔐 **PCA transforms** this into 28 simplified features to protect privacy
- 🎯 **Each feature** captures different aspects of transaction behavior
- 📈 **Value range**: Typically -5 to +5, but can go beyond
- 🤖 **Used together** to detect fraudulent patterns

### Example:
```
Legitimate Transaction:     V1 = -1.36, V2 = -0.07, ... (values close to 0 or negative)
Fraudulent Transaction:     V1 = 2.5,   V2 = 3.5,  ... (larger positive values)
```

---

## 🚨 How to Create a Fraudulent Transaction

### Method 1: Use Quick Button
1. Click **"📊 Load Fraud Sample"** button
2. Click **"Analyze Transaction"**
3. See the fraud prediction!

### Method 2: Manual Entry
Enter values that deviate from normal patterns:

```
High Amount + Extreme Values = FRAUD
Amount:     3500.00   (instead of typical 50-200)
V1:         2.5       (instead of -1.36)
V2:         3.5       (instead of -0.07)
V3:         -2.1      (extreme negative)
... more extreme values ...
```

### Method 3: Copy-Paste Fraud Sample
```
Amount: 3500
V1: 2.5, V2: 3.5, V3: -2.1, V4: 2.3, V5: 1.8, V6: 2.5
V7: -2.3, V8: 3.1, V9: 1.5, V10: -2.4, V11: 2.1, V12: 3.4
V13: -2.5, V14: 1.9, V15: 2.6, V16: -1.8, V17: 3.2, V18: -2.1
V19: 1.7, V20: -1.9, V21: 2.4, V22: 1.5, V23: -1.8, V24: 2.3
V25: -2.1, V26: 1.6, V27: 2.5, V28: 0.8
```

---

## ✅ How to Create a Legitimate Transaction

### Method 1: Use Quick Button
1. Click **"✅ Load Legit Sample"** button
2. Click **"Analyze Transaction"**
3. See the legit prediction!

### Method 2: Manual Entry
Enter values close to 0 with normal amount:

```
Low Amount + Normal Values = LEGITIMATE
Amount:     89.50    (normal purchase)
V1:         -1.4     (close to typical)
V2:         -0.1     (close to typical)
V3:         2.5      (moderate)
... more normal values ...
```

### Method 3: Copy-Paste Legitimate Sample
```
Amount: 89.50
V1: -1.4, V2: -0.1, V3: 2.5, V4: 3.4, V5: -0.7, V6: -0.8
V7: -0.6, V8: -0.3, V9: 0.5, V10: 0.2, V11: 0.1, V12: -0.5
V13: -0.6, V14: -1.0, V15: -0.3, V16: 1.5, V17: -0.5, V18: 0.2
V19: 0.0, V20: 0.4, V21: 0.3, V22: 0.0, V23: 0.3, V24: -0.1
V25: 0.1, V26: 0.1, V27: -0.2, V28: 0.0
```

---

## 🎮 Keyboard Navigation Guide

### ⬇️ Arrow Down Key
```
Press Down Arrow (↓) in Amount field
    ↓
    V1 field gets focus
    ↓
    Enter V1 value
    ↓
    Press Down Arrow again
    ↓
    V2 field gets focus
    ... and so on
```

### ⬆️ Arrow Up Key
```
Go backwards through fields
V5 → Press Up ↑ → V4 → Press Up ↑ → V3 → etc.
```

### ☑️ After Last Field (V28)
- Press **Enter** to submit form
- Or click **"Analyze Transaction"** button
- Or press **Tab** to go to buttons

---

## 📋 Complete Testing Checklist

### Quick Test Route:
1. ✅ Click **"Load Fraud Sample"** → See high fraud probability
2. ✅ Click **"Clear All"** → Clear form
3. ✅ Click **"Load Legit Sample"** → See low fraud probability
4. ✅ Try **arrow key navigation** → Verify it moves through fields

### Manual Testing Route:
1. ✅ Enter Amount: `5000`
2. ✅ Enter V1: `3` (high fraud indicator)
3. ✅ Use Down Arrow to go to V2
4. ✅ Enter V2: `2`
5. ✅ Continue with Down Arrow through V3-V28
6. ✅ Click "Analyze" → Should show FRAUDULENT

---

## 🎯 Sample Numbers Comparison

| Type | Amount | V1 | V2 | V3 | V4 | Typical Result |
|------|--------|-------|-------|-------|-------|----------------|
| **Fraud** | 3500 | 2.5 | 3.5 | -2.1 | 2.3 | ⚠️ 85%+ Fraud |
| **Legit** | 89.50 | -1.4 | -0.1 | 2.5 | 3.4 | ✅ 85%+ Legit |

---

## 💡 Pro Tips

1. **For Fraud**: Use **positive large values** (>2) across most features
2. **For Legit**: Use values **close to 0** or **negative small values**
3. **Amount Matters**: Large amount (1000+) + extreme values = strong fraud signal
4. **Use Samples**: Easiest way - click the sample buttons!
5. **Test Multiple**: Try different combinations to see how model reacts

---

## ❓ Troubleshooting

**Q: My numbers don't show any result**
A: Make sure all 28 V fields have numbers. Use the sample buttons!

**Q: Arrow keys aren't moving between fields**
A: Ensure you're pressing the Down Arrow (↓) key while in an input field.

**Q: Can I see actual feature names?**
A: No - they're anonymized for privacy. But you can see patterns in the code or docs.

**Q: What if I submit partial data?**
A: The system fills missing fields with 0. Better to use sample data.

---

## 📖 For More Details

See these documents in the `docs/` folder:
- **UI_FEATURE_GUIDE.md** - Comprehensive feature explanation
- **API_DOCUMENTATION.md** - API usage and examples
- **ARCHITECTURE.md** - System design
- **README.md** - Full project documentation

---

**Version**: 1.0.0 | **Last Updated**: March 2026
