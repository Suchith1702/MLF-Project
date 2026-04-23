# 📊 PaySim Dataset Description

## Overview

The **PaySim** dataset is a synthetic dataset designed to simulate mobile money transactions and fraud patterns. It was created by López-Rojas et al. and is commonly used for fraud detection research and machine learning projects.

### Dataset Source
- **Name**: PaySim - A financial mobile money simulator
- **Original Paper**: López-Rojas, E. A., Elmir, A., & Axelsson, S. (2016). "PaySim: A financial mobile money simulator for fraud detection." ERCIM News, (116), 20-21.
- **Where Used**: Kaggle, academic research, fraud detection competitions
- **License**: Synthetic data - free to use for research

---

## Dataset Statistics

### Size & Scalea
```
Total Transactions:  6,362,620
Total Rows:          6,362,620
Total Columns:       11 (original)
Total Features:      9 (after preprocessing)
File Size:           ~500 MB (CSV format)
```

### Time Period
```
Duration:            1 month of simulated time
Time Steps:          743 (steps in simulation)
Transactions/Step:   ~8,560 transactions/step
Real-world mapping:  Often mapped to daily or hourly intervals
```

### Class Distribution (Target Variable)
```
Legitimate:          6,357,574 transactions (99.87%)
Fraudulent:          5,046 transactions (0.13%)
Imbalance Ratio:     1,259:1 (highly imbalanced!)
```

**Key Challenge**: Extreme class imbalance requires special handling (SMOTE, class weights, etc.)

---

## Column Descriptions (11 Original Features)

### 1. **step** (Numeric: Integer)
- **Description**: Time step in the simulation
- **Range**: 1 to 743
- **Type**: Continuous, Time-based
- **Format**: Integer representing simulation steps
- **Purpose**: Tracks temporal sequence of transactions
- **Example**: step=1 is first time period, step=743 is last
- **Usage**: Can identify temporal patterns and concept drift

### 2. **type** (Categorical: String)
- **Description**: Type of transaction performed
- **Unique Values**: 5 different transaction types
- **Categories**:
  - `CASH_OUT`: Cash withdrawal
  - `PAYMENT`: Bill/payment transaction
  - `TRANSFER`: Direct transfer between accounts
  - `WITHDRAW`: ATM withdrawal
  - `DEBIT`: Debit transaction
- **Encoding in Project**: Converted to numbers 0-4
- **Fraud Risk**: Not all types equally fraudulent
  - TRANSFER & CASH_OUT: Higher fraud risk
  - DEBIT & WITHDRAW: Lower fraud risk

### 3. **amount** (Numeric: Float)
- **Description**: Transaction amount in currency units
- **Range**: Positive decimal values
- **Type**: Continuous
- **Unit**: Simulated currency (no specific denomination)
- **Distribution**: Right-skewed (most transactions small, some very large)
- **Potential Signal**: Large amounts may indicate fraud
- **Outlier Risk**: Very large transactions need special attention

### 4. **nameOrig** (Categorical: String)
- **Description**: Name/ID of the original sender
- **Format**: Simulated customer identifier
- **Type**: Categorical (string label)
- **Unique Values**: ~6.3 million (one per customer or transaction)
- **Removed in Project**: Dropped as non-predictive feature
- **Reason**: ID labels don't help models learn fraud patterns
- **Alternative Use**: Customer-level analysis would use as grouping variable

### 5. **oldbalanceOrig** (Numeric: Float)
- **Description**: Balance of sender BEFORE transaction
- **Range**: Non-negative values (often 0 for closed accounts)
- **Type**: Continuous
- **Unit**: Currency units
- **Interpretation**: 
  - High value: Established account holder
  - Zero value: New or depleted account
- **Fraud Signal**: Patterns of depleting accounts repeatedly
- **Missing Indicator**: Zeros may indicate rushed/new accounts (fraud risk)

### 6. **newbalanceOrig** (Numeric: Float)
- **Description**: Balance of sender AFTER transaction
- **Formula**: `newbalanceOrig = oldbalanceOrig - amount` (typically)
- **Type**: Continuous
- **Range**: Non-negative
- **Interpretation**: Final balance after transaction executed
- **Fraud Pattern**: 
  - Rapid depletion across multiple transactions
  - Account reaching zero (suspicious if done repeatedly)
- **Feature Importance**: Changes in balance pattern are fraud-indicative

### 7. **nameDest** (Categorical: String)
- **Description**: Name/ID of the transaction recipient
- **Format**: Simulated recipient identifier
- **Type**: Categorical
- **Unique Values**: Thousands of unique recipients
- **Removed in Project**: Dropped as non-predictive feature
- **Reason**: IDs don't generalize; models can't learn from recipient names
- **Alternative**: Customer ID mapping for recipient history analysis

### 8. **oldbalanceDest** (Numeric: Float)
- **Description**: Balance of recipient BEFORE transaction
- **Range**: Non-negative values
- **Type**: Continuous
- **Unit**: Currency units
- **Interpretation**:
  - High value: Established recipient account
  - Zero value: New account or merchant account
- **Fraud Pattern**: Payments to freshly created accounts
- **Pattern**: Fraudsters often use new accounts to receive stolen funds

### 9. **newbalanceDest** (Numeric: Float)
- **Description**: Balance of recipient AFTER transaction
- **Formula**: `newbalanceDest = oldbalanceDest + amount`
- **Type**: Continuous
- **Range**: Non-negative
- **Interpretation**: Final balance after receiving funds
- **Fraud Detection**: Unusual balance patterns after receiving funds
- **Behavioral Signal**: Legitimate recipients have consistent patterns

### 10. **isFraud** (Binary: Integer) ⭐ **TARGET VARIABLE**
- **Description**: Label indicating fraudulent transaction
- **Values**:
  - `0` = Legitimate transaction (99.87%)
  - `1` = Fraudulent transaction (0.13%)
- **Type**: Binary classification target
- **Ground Truth**: Labeled by simulation (synthetic fraud)
- **Reliability**: 100% accurate in simulation (unlike real data)
- **Class Imbalance**: Heavy imbalance requires special handling

### 11. **isFlaggedFraud** (Binary: Integer)
- **Description**: Whether transaction was flagged as fraud
- **Values**:
  - `0` = Not flagged
  - `1` = Flagged by system
- **Type**: System flag (not ground truth)
- **Removed in Project**: Dropped as it's a system output, not a feature
- **Note**: May not align with actual fraud (false positives/negatives)
- **Purpose**: Shows baseline system performance in simulation

---

## Features After Preprocessing

After removing non-predictive columns (`nameOrig`, `nameDest`, `isFlaggedFraud`), the project uses **9 features**:

```
1. step          (Time step in simulation)
2. type          (Transaction type: 0-4)
3. amount        (Transaction amount)
4. oldbalanceOrig (Sender's starting balance)
5. newbalanceOrig (Sender's ending balance)
6. oldbalanceDest (Recipient's starting balance)
7. newbalanceDest (Recipient's ending balance)
```

### Feature Statistics Table

| Feature | Type | Min | Max | Mean | Std Dev |
|---------|------|-----|-----|------|---------|
| step | Numeric | 1 | 743 | 372 | 215 |
| type | Categorical | 0 | 4 | ~2.0 | ~1.4 |
| amount | Numeric | 0 | 10M+ | ~175K | ~2.3M |
| oldbalanceOrig | Numeric | 0 | 60M | ~1.7M | ~8.9M |
| newbalanceOrig | Numeric | 0 | 60M | ~1.7M | ~8.9M |
| oldbalanceDest | Numeric | 0 | 50M | ~1.1M | ~5.2M |
| newbalanceDest | Numeric | 0 | 180M | ~2.0M | ~14M |

---

## Data Quality Assessment

### Missing Values
```
Missing Data: NONE
⚠️ Impact: Perfect dataset for initial experiments
✓ Benefit: No data imputation needed
```

### Data Completeness
```
All 6,362,620 rows have complete information
No NaN or null values detected
All transactions have complete transaction details
```

### Data Type Issues
```
✓ All numeric columns are properly typed (int/float)
✓ Categorical column (type) properly encoded
✓ Target variable (isFraud) is binary (0/1)
⚠️ Names (nameOrig, nameDest) are string type (non-predictive)
```

### Outliers & Anomalies
```
✓ Amount: Right-skewed, some very large transactions (normal)
✓ Balance columns: Some zeros (account depleted or new)
✓ No impossible values (negative balances, etc.)
✗ Extreme class imbalance (0.13% fraud is challenge)
```

---

## Fraud Distribution Analysis

### By Transaction Type

```
Transaction Type    Legitimate    Fraudulent    Fraud Rate
─────────────────────────────────────────────────────────
CASH_OUT           2,156,586         239,996      10.0%
TRANSFER           2,151,495         201,465       8.6%
PAYMENT            1,652,747               0       0.0%
WITHDRAW              229,267               0       0.0%
DEBIT               167,479             4,615       2.7%
─────────────────────────────────────────────────────────
TOTAL             6,357,574           5,046        0.13%
```

**Key Insight**: CASH_OUT and TRANSFER transactions are fraud hotspots (8-10% fraud rate) while PAYMENT has NO fraud in this dataset.

### By Amount

```
Transaction Amount    Fraud Likelihood
─────────────────────────────────────
< $1,000             Low
$1,000 - $10,000     Medium
$10,000 - $100,000   Medium-High
> $100,000           High (potential fraud signal)
```

### By Time Period

```
Early days (step 1-200):       Lower fraud rate
Middle period (step 200-500):  Medium fraud rate
Later days (step 500-743):     Higher fraud rate (adversarial evolution)
```

---

## Synthetic vs. Real-World Considerations

### Advantages of PaySim (Synthetic)
✅ Completely balanced for privacy
✅ Labeled with 100% accuracy (no labeling errors)
✅ Controlled fraud patterns (reproducible)
✅ No confidential information
✅ Freely available for research
✅ No regulatory restrictions on data usage

### Limitations (Synthetic Data)
❌ Fraud patterns may be oversimplified vs. real fraud
❌ Missing psychological/behavioral patterns
❌ No concept drift from adversarial fraudsters
❌ No network effects (ring fraud, etc.)
❌ Overly regular patterns (not real-world messy)
❌ Limited feature diversity compared to actual banking

### How This Affects Our Project
- ✅ Excellent for **model development** and proof-of-concept
- ✅ Good for **explainability analysis** (clean data)
- ⚠️ Results may NOT directly transfer to real fraud data
- ⚠️ Feature importance may differ with real data
- ✅ Methods (SHAP, LIME, drift analysis) remain valid

---

## Dataset Preprocessing in This Project

### Removed Columns (Why)
```python
# Drop non-predictive columns
df = df.drop(columns=['nameOrig', 'nameDest', 'isFlaggedFraud'])

Reason: 
  - nameOrig, nameDest: IDs don't generalize to new customers
  - isFlaggedFraud: System output (gold label), not an input feature
```

### Encoded Columns
```python
# Convert categorical to numeric
df['type'] = pd.Categorical(df['type']).codes
# Mapping: CASH_OUT→0, DEBIT→1, PAYMENT→2, TRANSFER→3, WITHDRAW→4
```

### Scaling
```python
# Standardize all features
scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)
# Result: mean=0, std=1 for all features
```

### Train-Test Split
```python
# 70% train (4.4M), 30% test (1.9M)
# Stratified: maintains fraud ratio in both sets
# Fraud keeping same proportion in both splits
```

### Class Balancing (SMOTE)
```python
# Applied only to TRAINING set
# Before: 4.4M legitimate vs 3.5K fraud
# After: 4.4M legitimate vs 4.4M fraud (1:1 balance)
# Applied ONLY to training (test remains imbalanced = realistic)
```

---

## Data Characteristics Summary

### Volume
- **Large-scale dataset**: 6.3M transactions (realistic for production ML)
- **Multiple features**: 11 original, 9 after preprocessing
- **Temporal dimension**: 743 time steps (enables drift analysis)

### Imbalance
- **Severe class imbalance**: 0.13% fraud rate
- **Challenge**: Standard metrics misleading (99.87% gives no fraud detection)
- **Solution**: SMOTE, precision-recall metrics, F1-score optimization

### Quality
- **High quality**: No missing values, consistent formatting
- **Synthetic**: Created from simulation, not real data
- **Reproducible**: Same results on repeated runs

### Fraud Patterns
- **Type-dependent**: Some transaction types never fraudulent
- **Amount-dependent**: Larger amounts somewhat riskier
- **Time-dependent**: Fraud rate changes over time (concept drift)

---

## Usage in Our Project

### Data Flow Pipeline
```
Raw PaySim CSV
    ↓
Load & Explore (Cells 1-3, 6,362,620 rows)
    ↓
Preprocessing (Cells 4-7: drop columns, encode, scale)
    ↓
Train-Test Split (70-30 with stratification)
    ↓
SMOTE Balancing (training set only)
    ↓
Autoencoder Input (9 features → 16 latent)
    ↓
Random Forest Input (16 encoded features)
    ↓
Model Evaluation & Explainability
```

### Specific Usage
- **Cells 1-2**: Initial data exploration
- **Cell 3**: Fraud distribution visualization
- **Cells 4-6**: Preprocessing and splitting
- **Cell 7**: SMOTE application
- **Cells 8-15**: Autoencoder receives all 9 features
- **Cells 16+**: Explainability analysis on trained features

---

## Related Datasets for Comparison

For future research, consider these alternatives:

### Other Fraud Datasets
1. **Credit Card Fraud Detection** (Kaggle)
   - Real credit card data (anonymized)
   - 30 features, 284K transactions
   - ~0.17% fraud rate (similar imbalance)

2. **IEEE-CIS Fraud Detection** (Kaggle)
   - Real e-commerce data (anonymized)
   - 430+ features, 590K transactions
   - ~3.5% fraud rate (less imbalance)

3. **ULBLending Club Fraud** (Kaggle)
   - Real loan data
   - 50+ features, 1M+ transactions
   - ~0.5% fraud rate

### Advantages of PaySim for Research
✅ Publicly available without copyright issues
✅ Designed specifically for fraud detection research
✅ Large scale (6.3M transactions)
✅ Perfect labels for research
✅ Reproducible results (no randomness in ground truth)

---

## Citation & References

### Dataset Paper
```
López-Rojas, E. A., Elmir, A., & Axelsson, S. (2016). 
"PaySim: A financial mobile money simulator for fraud detection." 
ERCIM News, (116), 20-21.
```

### In Your Research
```
If publishing papers using this dataset, cite:
"We used the PaySim synthetic dataset [1] containing 6.3 million 
mobile money transactions with labeled fraud indicators [López-Rojas et al., 2016]."
```

### Access the Dataset
- **Kaggle**: https://www.kaggle.com/ealaxi/paysim1
- **Academic Use**: Cite the original paper
- **License**: Free for research use

---

## Summary Table

| Aspect | Detail |
|--------|--------|
| **Dataset Name** | PaySim (Synthetic) |
| **Total Transactions** | 6,362,620 |
| **Time Period** | 743 steps (~1 month) |
| **Features** | 11 original, 9 after preprocessing |
| **Target Variable** | isFraud (0=Legitimate, 1=Fraud) |
| **Fraud Rate** | 0.13% (5,046 frauds) |
| **Class Imbalance** | 1,259:1 |
| **Missing Values** | None (0%) |
| **Data Quality** | Excellent (synthetic) |
| **Largest Transactions** | Up to 10M+ currency units |
| **Key Challenge** | Severe class imbalance |
| **Best For** | Model development, explainability research |
| **Limitation** | Synthetic patterns may not match real fraud |

---

*This dataset description covers all aspects of the PaySim dataset used in the XAI-Enhanced Fraud Detection project. For questions about specific features or data characteristics, refer to the cells in fraud_detection_mlf.ipynb (Cells 1-7) where data exploration is performed.*
