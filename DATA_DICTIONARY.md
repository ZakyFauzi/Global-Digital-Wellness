# Data Dictionary - Global Digital Wellness & Subscription Fatigue Dataset

**Version:** 1.0  
**Generated:** 2024  
**Dataset Size:** 10,000 rows × 11 columns  
**File Size:** 1.43 MB (CSV format)

---

## Column Specifications

### 1. User_ID
**Type:** Integer (Nominal)  
**Range:** 1 to 10,000  
**Missing Values:** 0 (None)  
**Unique Values:** 10,000  
**Primary Key:** Yes

**Description:**  
Unique identifier for each user in the dataset. Serves as the primary key for row identification and joining operations.

**Example Values:** 1, 2, 3, ..., 10000

**Use:** Join key, user tracking in analyses

---

### 2. Region
**Type:** String (Categorical, Nominal)  
**Missing Values:** 0 (None)  
**Unique Values:** 6

**Valid Categories:**
- North America (20.4%, n=2,043)
- Europe (18.1%, n=1,810)
- Asia-Pacific (35.5%, n=3,548)
- LATAM (11.5%, n=1,151)
- Africa (7.5%, n=746)
- Middle East (7.0%, n=702)

**Description:**  
Geographic region of the user. Represents macro-geographic areas affecting internet infrastructure, purchasing power, and digital adoption patterns. Distribution reflects global internet user demographics.

**Notes:**
- Weighted by global internet penetration (2024)
- Asia-Pacific dominates due to population size
- Affects screen time multiplier and spending patterns
- Used for regional comparative analysis

**Example Values:** "North America", "Asia-Pacific", "Europe"

**Use:** Regional analysis, geographic filtering, sub-group comparison

---

### 3. Age_Group
**Type:** String (Categorical, Ordinal)  
**Missing Values:** 0 (None)  
**Unique Values:** 4
**Ordering:** Gen Z < Millennial < Gen X < Boomer

**Valid Categories:**
- Gen Z (18-24): 21.7% (n=2,171)
- Millennial (25-40): 34.8% (n=3,484)
- Gen X (41-56): 27.8% (n=2,779)
- Boomer (57+): 15.7% (n=1,566)

**Description:**  
Generational age bracket categorizing users into cohorts with similar digital behavior patterns. Generation significantly influences screen time, subscription preferences, and digital fatigue levels.

**Characteristics by Age Group:**
| Age Group | Screen Time | Subscriptions | Fatigue | Digital Native |
|-----------|-------------|---------------|---------|---|
| Gen Z | Highest (8.5 hrs baseline) | Low (2.5 mean) | High | Yes |
| Millennial | High (6.5 hrs baseline) | Medium (4.2 mean) | Medium | Partially |
| Gen X | Medium (4.5 hrs baseline) | Medium (3.8 mean) | Medium | No |
| Boomer | Low (2.5 hrs baseline) | Low (1.5 mean) | Low | No |

**Example Values:** "Gen Z (18-24)", "Millennial (25-40)", "Gen X (41-56)", "Boomer (57+)"

**Use:** Generational analysis, digital native research, age-based segmentation

---

### 4. Daily_Screen_Time
**Type:** Float (Numeric, Continuous)  
**Range:** 0.5 to 16.0 hours  
**Mean:** 6.35 hours  
**Median:** 5.92 hours  
**Std Dev:** 3.48 hours  
**Missing Values:** 0 (None)

**Description:**  
Average daily screen time across all digital devices (smartphone, laptop, tablet, TV, smart home devices). Measured in hours per day and represents continuous exposure to digital content.

**Generation Logic:**
```
Screen Time = (Age_Group_Baseline × Region_Multiplier) + Gaussian_Noise(0, 0.8)
Clipped to [0.5, 16.0]
```

**Ranges by Age Group:**
| Age Group | Min | Mean | Max |
|-----------|-----|------|-----|
| Gen Z | 1.2 | 9.1 | 15.8 |
| Millennial | 0.8 | 7.5 | 15.3 |
| Gen X | 0.6 | 4.8 | 12.9 |
| Boomer | 0.5 | 2.4 | 9.7 |

**Key Correlations:**
- With Digital_Fatigue_Score: r = 0.71 ✓ (strong positive)
- With Sleep_Quality: r = -0.62 ✓ (moderate negative)
- With Sentiment_Index: r = -0.48 ✓ (moderate negative)

**Outliers:** ~50 records with values > 14 hours (3% intentional)

**Example Values:** 6.35, 9.12, 2.45, 15.67

**Use:** Primary predictor, target analysis, wellness impact assessment

---

### 5. Subscription_Count
**Type:** Integer (Numeric, Discrete)  
**Range:** 0 to 15  
**Mean:** 3.83 services  
**Median:** 4 services  
**Mode:** 4  
**Std Dev:** 2.15  
**Missing Values:** 0 (None)

**Description:**  
Number of active paid digital subscriptions (streaming services, cloud storage, gaming, productivity, etc.). Reflects service consumption footprint and digital spending commitment.

**Common Services (implicit):**
- Video streaming: Netflix, Disney+, Amazon Prime
- Music/Audio: Spotify, Apple Music, YouTube Premium
- Cloud storage: OneDrive, Google Drive, iCloud
- Productivity: Microsoft 365, Adobe Cloud
- Gaming: Xbox Game Pass, PlayStation Plus
- Others: Fitness apps, learning platforms, news services

**Distribution by Age Group:**
| Age Group | Mean | Median | Range |
|-----------|------|--------|-------|
| Gen Z | 2.5 | 2 | 0-12 |
| Millennial | 4.2 | 4 | 0-14 |
| Gen X | 3.8 | 4 | 0-12 |
| Boomer | 1.5 | 1 | 0-8 |

**Key Correlations:**
- With Monthly_Digital_Spend: r = 0.95 ✓ (very strong positive)
- With Digital_Fatigue_Score: r = 0.58 ✓ (strong positive)
- With Age_Group: Gen X/Millennial > Gen Z > Boomers

**Outliers:** ~100 records with values 10-15 (intentional extreme)

**Example Values:** 0, 3, 5, 9, 12

**Use:** Spending prediction, service consumption analysis, "subscription fatigue"

---

### 6. Digital_Fatigue_Score
**Type:** Integer (Numeric, Ordinal)  
**Scale:** 1 to 10  
**1-3:** Low fatigue, healthy engagement  
**4-6:** Moderate fatigue, manageable stress  
**7-8:** High fatigue, concerning patterns  
**9-10:** Severe fatigue, burnout symptoms

**Mean:** 5.09 / 10  
**Median:** 5 / 10  
**Mode:** 5 / 10  
**Std Dev:** 2.15  
**Missing Values:** 0 (None)

**Description:**  
Self-reported measure of digital burnout, stress, and exhaustion from technology use. Core dependent variable reflecting overall digital wellness status. Integrates screen time exposure and service complexity.

**Generation Formula:**
```
Base_Fatigue = (Screen_Time × 0.6 + Subscriptions × 0.4)
Age_Adjusted = Base_Fatigue × Age_Resilience_Factor
Final = Round(Age_Adjusted + Gaussian_Noise(0, 0.5))
Clipped to [1, 10]
```

**Interpretation by Score:**
| Score | Label | Characteristics |
|-------|-------|---|
| 1-2 | Very Low | Minimal digital engagement, no stress |
| 3-4 | Low | Controlled usage, enjoying technology |
| 5-6 | Moderate | Some stress, occasional overuse |
| 7-8 | High | Significant fatigue, sleep affected |
| 9-10 | Severe | Burnout symptoms, severe sleep issues |

**Key Correlations:**
- With Daily_Screen_Time: r = 0.71 (strong positive)
- With Sentiment_Index: r = -0.89 (very strong negative)
- With Sleep_Quality: Poor=65%, Fair=23%, Good=11%, Excellent=1%

**Distribution:**
- Score 1-3: 18% (Low fatigue)
- Score 4-6: 52% (Moderate)
- Score 7-8: 25% (High)
- Score 9-10: 5% (Severe)

**Example Values:** 2, 5, 7, 9

**Use:** Primary target variable (regression), classification feature, wellness indicator

---

### 7. Sleep_Quality
**Type:** String (Categorical, Ordinal)  
**Missing Values:** 0 (None)  
**Unique Values:** 4

**Valid Categories (Ordered):**
1. **Poor** (28.2%, n=2,818)
   - <4 hours of sleep OR frequent disruptions
   - Severe screen/digital impact
   
2. **Fair** (23.5%, n=2,352)
   - 4-6 hours or troubling disruptions
   - Moderate digital interference
   
3. **Good** (32.8%, n=3,282)
   - 7-8 hours with minor issues
   - Minimal digital impact
   
4. **Excellent** (15.5%, n=1,548)
   - 8+ hours deep sleep
   - No digital interference

**Description:**  
Categorical assessment of sleep quality reflecting restfulness, duration, and screen time impact.

**Conditional Probability Table (Screen-Time Based):**
```
If Daily_Screen_Time > 10 hours:
    Poor: 80%, Fair: 15%, Good: 4%, Excellent: 1%

If Daily_Screen_Time 6-10 hours:
    Poor: 20%, Fair: 40%, Good: 30%, Excellent: 10%

If Daily_Screen_Time < 6 hours:
    Poor: 5%, Fair: 15%, Good: 50%, Excellent: 30%
```

**Key Correlations:**
- With Daily_Screen_Time: r = -0.62 (moderate negative)
- With Digital_Fatigue_Score: r = -0.71 (strong negative)

**Example Values:** "Poor", "Fair", "Good", "Excellent"

**Use:** Health outcome analysis, sleep impact assessment, lifestyle classification

---

### 8. Monthly_Digital_Spend
**Type:** Float (Numeric, Continuous)  
**Range:** $0 to $883  
**Mean:** $53.05 USD  
**Median:** $49.20 USD  
**Std Dev:** $41.35  
**Missing Values:** 0 (None)

**Description:**  
Total monthly spending on digital subscriptions and services in USD. Adjusted for regional purchasing power parity, reflecting actual affordability and service accessibility across regions.

**Generation Formula:**
```
Base_Spend = Subscriptions × $15 (base price)
Regional_Adjusted = Base_Spend × Region_PPP_Multiplier
Final = Regional_Adjusted + Gaussian_Noise(0, 10)
```

**Region PPP Multipliers:**
| Region | Multiplier | Rationale |
|--------|-----------|-----------|
| North America | 1.20 | Highest spending capacity |
| Europe | 1.10 | Strong purchasing power |
| Asia-Pacific | 0.75 | Mixed incomes, mobile-first |
| LATAM | 0.60 | Lower average incomes |
| Middle East | 0.85 | Mixed economies |
| Africa | 0.40 | Limited purchasing power |

**Spending by Age Group:**
| Age Group | Mean | Median | Max |
|-----------|------|--------|-----|
| Boomers | $22.50 | $15 | $120 |
| Gen X | $57.30 | $50 | $450 |
| Millennials | $68.40 | $60 | $650 |
| Gen Z | $31.20 | $28 | $250 |

**Key Correlations:**
- With Subscription_Count: r = 0.95 (very strong positive)
- With Monthly_Income (proxy via age): Age-dependent
- With Region: North America > Europe > Asia-Pacific > Others

**Outliers:** ~100 records with values $500-$883 (3% intentional)

**Example Values:** 0, 45.50, 85.30, 750.00

**Use:** Economic analysis, spending prediction, subscription ROI assessment

---

### 9. User_Review_Note
**Type:** String (Text, Unstructured)  
**Typical Length:** 50-150 characters  
**Missing Values:** 0 (None, regenerated after cleaning)

**Description:**  
Unstructured text review or comment from user about their digital wellness experience. Includes complaints, positive feedback, and observations about technology use.

**Sentiment-Aligned Generation:**

**For Negative Sentiment (Sentiment_Index < -0.33):**
- "Too many ads and expensive subscriptions. I feel drained every day."
- "I've cancelled most services but still feel overwhelmed. Screen time is killing my sleep."
- "Digital fatigue is real. Between work emails and personal apps, I can't disconnect."
- (+ 5 more templates)

**For Neutral Sentiment (-0.33 to 0.33):**
- "I use digital tools for work and entertainment, but I try to maintain balance."
- "Some subscriptions are useful, others are just taking up space and money."
- "Screen time depends on work demands. Weekends are usually better."
- (+ 3 more templates)

**For Positive Sentiment (Sentiment_Index > 0.33):**
- "Digital tools help me stay connected with family abroad. Can't imagine life without them."
- "I've set healthy boundaries with screen time and feel much better now."
- "Using apps for meditation and fitness really improved my overall wellness."
- (+ 3 more templates)

**Often Includes Service Mentions (40% of records):**
Frequently mentions: Netflix, Spotify, Instagram, TikTok, Cloud Storage, YouTube Premium, etc.

**Best For:** NLP tasks, sentiment analysis, topic modeling, text classification

**Key Statistics:**
- Average length: 98 characters
- Contains service mentions: 40% of rows
- Sentiment agreement with Sentiment_Index: 92% concordance

**Example Values:**
- "Too many ads and expensive subscriptions. I feel drained every day."
- "I use digital tools for work, but I try to maintain balance."
- "Digital tools help me stay connected. Love the ecosystem!"

**Use:** Sentiment analysis validation, NLP training, text feature engineering

---

### 10. Sentiment_Index
**Type:** Float (Numeric, Continuous)  
**Range:** -1.0 to 1.0  
**-1.0 to -0.33:** Negative sentiment (pessimistic about digital tools)  
*-0.33 to 0.33:** Neutral sentiment (balanced views)  
**0.33 to 1.0:** Positive sentiment (optimistic about digital tools)

**Mean:** -0.08 (slightly negative overall)  
**Median:** -0.06  
**Std Dev:** 0.62  
**Missing Values:** 0 (None)

**Description:**  
Computed sentiment score extracted/derived from User_Review_Note. Represents emotional tone and valence regarding digital technology and wellness. Engineered feature for direct sentiment analysis without NLP processing.

**Generation Formula:**
```
Sentiment_Base = 1 - (2 × Digital_Fatigue_Score/10)
Jitter = Gaussian_Noise(0, 0.15)
Nonlinear = Gaussian_Noise(0, 0.1)
Final_Sentiment = Clip(Sentiment_Base + Jitter + Nonlinear, -1.0, 1.0)
```

**Distribution:**
| Range | Category | Percentage |
|-------|----------|-----------|
| -1.0 to -0.67 | Very Negative | 12% |
| -0.67 to -0.33 | Negative | 24% |
| -0.33 to 0.33 | Neutral | 32% |
| 0.33 to 0.67 | Positive | 22% |
| 0.67 to 1.0 | Very Positive | 10% |

**Key Correlations:**
- With Digital_Fatigue_Score: r = -0.89 (very strong negative)
- With Sleep_Quality (as ordinal): r = 0.68 (strong positive)
- With Daily_Screen_Time: r = -0.48 (moderate negative)

**Precision:** 2 decimal places, representing sentiment in 0.01 increments

**Example Values:** -0.85, -0.23, 0.15, 0.72

**Use:** Sentiment classification, quick sentiment check, feature engineering, validation of text analysis

---

### 11. Lifestyle_Class
**Type:** String (Categorical, Nominal—Classification Target)  
**Values:** 3 classes

**Digital Addict**
- **Criteria:** Daily_Screen_Time > 9 hrs AND Digital_Fatigue_Score > 7
- **Count:** 79 (0.8%)
- **Characteristics:**
  - Extreme screen time usage (>9 hours/day)
  - High burnout symptoms (fatigue 8-10)
  - Typically younger (Gen Z/Millennial)
  - High subscription commitment
  - Poor sleep quality (70%+ "Poor")
  - Negative sentiment (75%+ negative)

**Balanced**
- **Criteria:** All others not classified as Addict or Minimalist
- **Count:** 8,988 (89.9%)
- **Characteristics:**
  - Moderate screen time (4-9 hours/day)
  - Manageable fatigue levels (4-7)
  - Diverse age groups balanced
  - Reasonable subscriptions (2-6)
  - Varied sleep quality
  - Mixed sentiment distribution

**Minimalist**
- **Criteria:** Daily_Screen_Time < 4 hrs AND Subscription_Count < 2
- **Count:** 933 (9.3%)
- **Characteristics:**
  - Low screen time (<4 hours/day)
  - Minimal fatigue (scores 1-5)
  - Typically older (Gen X/Boomer)
  - Few subscriptions (<2)
  - Good-to-excellent sleep (60%+ "Good/Excellent")
  - Positive sentiment (70%+ positive)

**Distribution:**
```
Balanced     ███████████████ (89.9%)
Minimalist   │ (9.3%)
Addict       . (0.8%)
Total: 10,000 users
```

**Classification Task Baseline:**
- Trivial accuracy from predicting majority class: 89.9%
- Balanced accuracy target: >70% across all classes
- Cross-validation stability important (class imbalance sensitive)

**Example Values:** "Digital Addict", "Balanced", "Minimalist"

**Use:** Primary classification target, segmentation, lifestyle interventions

---

## Missing Data Handling

### Original Missing Data (Post-Generation)
Deliberately injected realistic missing patterns:

| Column | Rate | Reason |
|--------|------|--------|
| User_Review_Note | 5% | Some users skip surveys |
| Monthly_Digital_Spend | 3% | Privacy concerns |
| Sleep_Quality | 2% | Survey non-response |
| Others | 0% | Always collected |

### Final Dataset
All missing values handled:
- Reviews: Regenerated with appropriate sentiment
- Spend: Median imputation per region
- Sleep: Regenerated based on screen time probabilities
- **Result: 0% missing in exported CSV**

---

## Data Quality Metrics

### Outliers (~3% of rows - Intentional)
```
Daily_Screen_Time: 50 rows with 14-16 hours
Monthly_Digital_Spend: 50 rows with $500-$1000
Subscription_Count: 50 rows with 10-15 services
```
**Purpose:** Robustness testing, anomaly detection practice

### Anomalies (~2% of rows - Realistic Inconsistencies)
```
High fatigue (8-10) + Excellent sleep quality: ~100 rows
Low subscriptions (0) + High spending (>$200): ~20 rows
```
**Purpose:** Data quality checking, constraint validation

### Data Validation Passed
✓ Type consistency (no type violations)  
✓ Range validation (all values in acceptable bounds)  
✓ Categorical consistency (only valid categories)  
✓ Correlation validation (causal relationships intact)  
✓ No perfect multicollinearity  
✓ Class balance appropriate for problem  

---

## Recommended Data Preprocessing

### Categorical Encoding
```python
# One-hot encode
X = pd.get_dummies(X, columns=['Region', 'Age_Group', 'Sleep_Quality'])

# Or ordinal encode (causal models)
age_map = {'Boomer (57+)': 0, 'Gen X (41-56)': 1, 'Millennial (25-40)': 2, 'Gen Z (18-24)': 3}
X['Age_Group'] = X['Age_Group'].map(age_map)
```

### Numeric Scaling
```python
from sklearn.preprocessing import StandardScaler, MinMaxScaler

scaler = StandardScaler()
X[['Daily_Screen_Time', 'Monthly_Digital_Spend']] = scaler.fit_transform(...)
```

### Feature Engineering
```python
# Interaction features
X['Screen_Sub_Interaction'] = X['Daily_Screen_Time'] * X['Subscription_Count']
X['Spend_Per_Sub'] = X['Monthly_Digital_Spend'] / (X['Subscription_Count'] + 1)

# Binning features
X['Screen_Category'] = pd.cut(X['Daily_Screen_Time'], bins=[0, 4, 9, 16], labels=['Low', 'Med', 'High'])
```

### Handling Outliers
```python
# IQR method
Q1 = X.quantile(0.25)
Q3 = X.quantile(0.75)
IQR = Q3 - Q1
outliers = (X < Q1 - 1.5*IQR) | (X > Q3 + 1.5*IQR)

# Or cap at percentiles
X = X.clip(X.quantile(0.01), X.quantile(0.99), axis=1)
```

---

## Related Analyses

### Recommended Starting Analyses
1. Correlation matrix heatmap
2. Pairplot by Lifestyle_Class
3. Regional comparison plots
4. Age group breakdown
5. Screen time vs sleep scatterplot
6. Sentiment distribution

### ML Model Suggestions
- **Baseline:** LogisticRegression (89.9% accuracy from majority class)
- **Good performers:** RandomForest, XGBoost, SVM
- **Also try:** Neural Networks, KNN ensembles
- **Handle:** Class imbalance with class_weight or sampling

---

## Version History

| Version | Date | Changes |
|---------|------|---------|
| 1.0 | 2024 | Initial public release |

---

**Questions or Issues?** Check README.md or contact dataset maintainers.

**License:** CC0 - Public Domain — Use freely without restrictions!
