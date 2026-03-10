# Global Digital Wellness & Subscription Fatigue Dataset

## 🌍 Overview

This is a **synthetic but realistic** dataset designed to explore the intersection of digital technology adoption, screen time addiction, subscription fatigue, and personal wellness globally. It features **10,000 users** across **6 geographic regions** with comprehensive behavioral and psychological metrics.

**Perfect for:** Machine Learning competitions, academic research, NLP projects, data visualization, and portfolio building.

---

## 📊 Dataset Highlights

| Metric | Value |
|--------|-------|
| **Total Rows** | 10,000 |
| **Total Columns** | 11 |
| **File Size** | 1.43 MB |
| **Missing Values** | 0% (cleaned) |
| **Regions** | 6 (North America, Europe, Asia-Pacific, LATAM, Africa, Middle East) |
| **Age Groups** | 4 (Gen Z, Millennial, Gen X, Boomer) |
| **Target Classes** | 3 (Digital Addict, Balanced, Minimalist) |

---

## 📋 Columns (11 total)

1. **User_ID** — Unique identifier (1 to 10,000)
2. **Region** — Geographic location (6 regions)
3. **Age_Group** — Generational bracket (ordinal, 4 categories)
4. **Daily_Screen_Time** — Hours per day (continuous, 0.5-16 range)
5. **Subscription_Count** — Number of paid services (discrete, 0-15)
6. **Digital_Fatigue_Score** — Self-reported fatigue level (ordinal, 1-10 scale)
7. **Sleep_Quality** — Sleep quality category (ordinal, 4 categories)
8. **Monthly_Digital_Spend** — USD spending on digital services (continuous)
9. **User_Review_Note** — Text review about digital wellness (text/NLP)
10. **Sentiment_Index** — Computed sentiment score (continuous, -1 to 1)
11. **Lifestyle_Class** — Target: Digital Addict / Balanced / Minimalist (3-class classification)

---

## 🎯 Use Cases

### 1. **Classification Tasks**
- Predict `Lifestyle_Class` from behavioral features
- Multi-class classification (3 balanced classes)
- Baseline accuracy benchmarks

### 2. **Regression Tasks**
- Predict `Digital_Fatigue_Score` (1-10 ordinal scale)
- Predict `Monthly_Digital_Spend` (USD amounts)
- Predict `Sentiment_Index` (-1 to 1 range)

### 3. **NLP & Text Analysis**
- Sentiment analysis on `User_Review_Note`
- Text classification by sentiment and lifestyle
- Opinion mining in wellness domain

### 4. **Exploratory Data Analysis (EDA)**
- Regional patterns in digital behavior
- Generational differences (Gen Z vs Boomers)
- Sleep vs. screen time correlations
- Age-based purchasing patterns

### 5. **Clustering & Segmentation**
- Identify user behavioral clusters
- Regional behavioral profiles
- Hidden patterns in digital wellness

---

## 📈 Data Quality Features

### ✓ Causal Relationships Built-In
- Age influences screen time (Gen Z ≈ 8.5 hrs → Boomers ≈ 2.5 hrs)
- Screen time drives fatigue score (correlation ≈ 0.71)
- Subscriptions correlate with spending (correlation ≈ 0.95)
- High fatigue → Negative sentiment (inverse correlation ≈ -0.89)
- High screen time → Poor sleep (80% when > 10 hrs)

### ✓ Realistic Data Challenges
- **Outliers (~3%)**: Extreme screen time (15-16 hrs), high spending ($500-1000)
- **Missing values (original)**: ~5% in reviews, ~3% in spending, ~2% in sleep
- **Data anomalies (~2%)**: Realistic inconsistencies (e.g., high fatigue + excellent sleep)
- **Regional variance**: Purchasing power parity adjustments applied

### ✓ Production-Ready Quality
- No duplicates
- Logical constraints enforced
- Missing values handled appropriately
- Realistic distributions and correlations

---

## 🚀 Quick Start

### Load the Dataset

```python
import pandas as pd

df = pd.read_csv('global_digital_wellness_dataset.csv')
print(df.head())
print(df.info())
print(df.describe())
```

### Basic Exploratory Analysis

```python
# Class distribution
print(df['Lifestyle_Class'].value_counts())

# Regional differences
print(df.groupby('Region')['Digital_Fatigue_Score'].mean())

# Age group analysis
print(df.groupby('Age_Group')['Daily_Screen_Time'].mean())

# Correlation analysis
corr = df[['Daily_Screen_Time', 'Subscription_Count', 'Digital_Fatigue_Score', 'Monthly_Digital_Spend']].corr()
print(corr)
```

### Train a Classification Model

```python
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import classification_report, confusion_matrix

# Prepare features and target
X = df[['Daily_Screen_Time', 'Subscription_Count', 'Monthly_Digital_Spend', 'Age_Group']]
y = df['Lifestyle_Class']

# Encode categorical features
X = pd.get_dummies(X, columns=['Age_Group'])

# Split data
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# Train model
model = RandomForestClassifier(n_estimators=100, random_state=42)
model.fit(X_train, y_train)

# Evaluate
y_pred = model.predict(X_test)
print(classification_report(y_test, y_pred))
print(confusion_matrix(y_test, y_pred))
```

---

## 🔍 Dataset Statistics

### Overall Statistics
- **Daily Screen Time**: Mean 6.35 hrs, Range 0.5-16 hrs
- **Digital Fatigue Score**: Mean 5.09/10, Range 1-10
- **Monthly Digital Spend**: Mean $53.05, Range $0-$855+
- **Subscription Count**: Mean 3.83, Range 0-15

### Geographic Distribution
- **Asia-Pacific**: 35.5% (3,548 users) — Largest segment
- **North America**: 20.4% (2,043 users) — High spending
- **Europe**: 18.1% (1,810 users) — Regulated markets
- **LATAM**: 11.5% (1,151 users) — Price-sensitive
- **Africa**: 7.5% (746 users) — Growing adoption
- **Middle East**: 7.0% (702 users) — Diverse access

### Lifestyle Class Distribution
- **Digital Addict**: 0.8% (79 users) — Extreme screen time + high fatigue
- **Balanced**: 89.9% (8,988 users) — Healthy digital habits
- **Minimalist**: 9.3% (933 users) — Low usage intentionally

---

## 🌐 Global Context

This dataset represents diverse digital behavior patterns worldwide:

| Region | Characteristics |
|--------|-----------------|
| **North America** | High screen time, expensive subscriptions, strong digital culture |
| **Europe** | Regulated markets (GDPR), privacy-conscious, balanced usage |
| **Asia-Pacific** | Largest user base, mobile-first, high engagement, diverse purchasing power |
| **LATAM** | Emerging adoption, price-sensitive, growing digital dependence |
| **Africa** | Low penetration, limited bandwidth, emerging smartphone adoption |
| **Middle East** | Diverse regulations, high usage, varied development levels |

---

## 💡 Column Details

### User_ID
- Unique identifier for each user
- Range: 1 to 10,000
- No duplicates or missing values

### Region
- Geographic location affecting digital behavior patterns
- Distribution weighted by global internet penetration
- Used for region-based analysis and comparison

### Age_Group
- Generational bracket reflecting digital behavior
- **Gen Z (18-24)**: Digital natives, highest screen time
- **Millennial (25-40)**: Early digital adopters, heavy users
- **Gen X (41-56)**: Late adopters, moderate-to-high usage
- **Boomer (57+)**: Selective digital engagement, lowest screen time

### Daily_Screen_Time
- Average daily hours across all devices (phone, laptop, tablet, TV)
- Key driver of fatigue and sleep issues
- Causal relationship with other features
- Range: 0.5 to 16 hours

### Subscription_Count
- Number of active paid subscriptions
- Examples: Netflix, Spotify, Cloud storage, Gaming pass, etc.
- Correlates with spending and age group
- Range: 0 to 15 services

### Digital_Fatigue_Score
- Self-reported measure of digital burnout/tiredness
- Ordinal scale 1-10
- Driven by screen time and subscription count
- Predicts lifestyle classification

### Sleep_Quality
- Categorical assessment of sleep quality
- **Poor**: <4 hrs or severe disruption
- **Fair**: 5-6 hrs with interruptions
- **Good**: 7-8 hrs with minor issues
- **Excellent**: 8+ hrs of deep sleep
- Influenced by screen time (inverse relationship)

### Monthly_Digital_Spend
- Total USD spending on digital services monthly
- Adjusted for regional purchasing power parity
- Highly correlated with subscription count
- Range: $0 to $860+ annually

### User_Review_Note
- Unstructured text review of digital wellness experience
- 50-150 characters typically
- Sentiment-aligned with Sentiment_Index
- NLP task suitable (sentiment analysis, text classification)

### Sentiment_Index
- Computed sentiment from review text
- Range: -1.0 (very negative) to 1.0 (very positive)
- Inverse correlation with Digital_Fatigue_Score (r ≈ -0.89)
- Engineered feature for quick sentiment tasks

### Lifestyle_Class (Target)
- **Digital Addict**: Screen_Time > 9 hrs AND Fatigue > 7
  - Extreme usage with burnout symptoms
  - 0.8% of population
  
- **Minimalist**: Screen_Time < 4 hrs AND Subscriptions < 2
  - Intentional low usage
  - 9.3% of population
  
- **Balanced**: All others
  - Healthy digital habits
  - 89.9% of population

---

## 📚 Recommended Approach

1. **Start with EDA**: Explore distributions and correlations
2. **Handle Features**: Encode categorical variables, scale numerics
3. **Try Models**: Start with simple baselines (LogisticRegression, DecisionTree)
4. **Progress to Advanced**: Random Forest, XGBoost, Neural Networks
5. **Evaluate Thoroughly**: Use cross-validation, multiple metrics
6. **Interpret Results**: Feature importance, SHAP values, model explanations

---

## 📞 Citation & License

**Dataset Name:** Global Digital Wellness & Subscription Fatigue Synthetic Dataset  
**Version:** 1.0  
**Generated:** 2024

**Citation:**
```
@dataset{digital_wellness_2024,
  title={Global Digital Wellness & Subscription Fatigue Synthetic Dataset},
  year={2024},
  url={https://kaggle.com/datasets/...}  
}
```

**License:** CC0 — Public Domain  
You are free to use, modify, and distribute this dataset without restrictions.

---

## 🛠️ Technical Notes

### Generation Methodology
- **Causal Logic**: Features engineered with realistic dependencies
- **Faker Library**: For diverse and realistic text generation
- **Numpy/Pandas**: Statistical distributions and data manipulation
- **Domain Knowledge**: Behavioral patterns from digital wellness research

### Data Generation Pipeline
1. Generate root features (Region, Age_Group) with realistic distributions
2. Simulate derived features (Screen_Time, Subscriptions) using causal logic
3. Calculate intermediate features (Fatigue_Score, Sleep_Quality)
4. Generate text reviews with sentiment alignment
5. Classify users into lifestyle categories
6. Inject realistic data challenges (3% outliers, 5-10% missing patterns)
7. Validate causal relationships and statistical properties

### Known Challenges
- **Class Imbalance**: Digital Addict is only 0.8% (use class weights or sampling)
- **Causal Features**: Relationships are engineered (not real-world)
- **Missing Data**: Handled post-generation (in production, might need imputation strategy)
- **Synthetic Nature**: Patterns are statistically realistic but not from real humans

---

## 🎯 Success Metrics

- **Classification Accuracy**: Baseline ≥ 89% (Balanced class dominance)
- **Cross-validation Stability**: CV scores close to test scores
- **Feature Importance**: Screen_Time and Subscriptions top predictors
- **Interpretability**: Clear causal paths in decision trees

---

**Ready for:** Kaggle, UCI Machine Learning Repository, Academic Research, Portfolio Projects

**Status:** ✅ Production-Ready | CC0 Licensed | No Restrictions
