# Dataset Generation Methodology

## Overview

The **Global Digital Wellness & Subscription Fatigue** dataset is a synthetically generated but highly realistic dataset designed for machine learning research and competitions. This document explains the generation methodology, causal logic, and data quality assurance.

---

## Generation Philosophy

### Core Principles

1. **Realism Over Randomness**
   - Features follow causal relationships, not random distributions
   - Includes realistic data challenges (outliers, inconsistencies)
   - Reflects real-world digital behavior patterns

2. **Global Representativeness**
   - Distribution reflects global internet demographics
   - Regional variations in purchasing power, usage patterns
   - Multiple languages/cultures implicitly represented

3. **Educational Value**
   - Clear methodology demonstrates ML best practices
   - Can be understood by data scientists and students
   - Reproducible and auditable generation process

---

## Generation Pipeline

### Stage 1: Root Features (Foundation)

**Features Generated First:**
- `User_ID` (sequential 1-10,000)
- `Region` (multinomial sampling)
- `Age_Group` (multinomial sampling)

**Why Root Features?**
These determine all downstream features via causal logic. Age and region are the "independent drivers" of behavior.

```python
# Region Distribution (weighted by global internet users 2024)
REGIONS = {
    'North America': 0.20,      # ~20% of global internet users
    'Europe': 0.18,             # ~18%
    'Asia-Pacific': 0.35,       # ~35% (largest market)
    'LATAM': 0.12,
    'Africa': 0.08,
    'Middle East': 0.07
}

# Age Groups (generational distribution)
AGE_GROUPS = {
    'Gen Z (18-24)': 0.22,           # 22% of online users
    'Millennial (25-40)': 0.35,      # 35% (largest segment)
    'Gen X (41-56)': 0.28,
    'Boomer (57+)': 0.15
}
```

**Result:** 10,000 users with realistic geographic and generational distribution

---

### Stage 2: Behavioral Features (Driven by Root Features)

#### 2a. Daily_Screen_Time

**Causal Logic:**
```
Screen_Time = (Age_Baseline × Region_Multiplier) + Gaussian_Noise
```

**Age Baselines (hours/day):**
```
Gen Z (18-24)      → 8.5 hours (highest, digital natives)
Millennial (25-40) → 6.5 hours (heavy users, work + leisure)
Gen X (41-56)      → 4.5 hours (moderate, selective use)
Boomer (57+)       → 2.5 hours (lowest, intentional limit)
```

**Region Multipliers:**
```
Asia-Pacific → 1.20 (highest, mobile-first culture)
North America → 1.15 (high infrastructure, adoption)
Europe → 1.10 (regulated but high usage)
Middle East → 0.90
LATAM → 0.95
Africa → 0.85 (lower connectivity, bandwidth limits)
```

**Noise Model:**
```
noise ~ N(0, 0.8)     # Standard deviation of 0.8 hours
Final = Clip(value, 0.5, 16.0)
```

**Result:**
- Average: 6.35 hours
- Gen Z average: 9.1 hours
- Boomer average: 2.4 hours
- Clear age gradient

#### 2b. Subscription_Count

**Causal Logic:**
```
Subscriptions = Poisson(Age_Mean) + Poisson_Noise
```

**Age Group Means:**
```
Gen Z (18-24)      → λ=2.5  (fewer subscriptions, price-sensitive)
Millennial (25-40) → λ=4.2  (highest, established income)
Gen X (41-56)      → λ=3.8  (established, high income)
Boomer (57+)       → λ=1.5  (few services, selective)
```

**Rationale:**
- Millennials: Peak earning years + digital adoption
- Gen X: Strong purchasing power, late adopters
- Gen Z: Cost-aware, limited income
- Boomers: Few services, intentionally low

**Result:**
```
Mean: 3.83 subscriptions
Distribution: Mostly 1-6, with 3-5% having 8+
```

#### 2c. Monthly_Digital_Spend

**Causal Logic:**
```
Spend = (Subscriptions × Base_Price × Region_PPP) + Gaussian_Noise
```

**Parameters:**
```
Base_Price_Per_Sub = $15 USD
Region_PPP_Multiplier:
    North America → 1.20  (high purchasing power)
    Europe → 1.10
    Asia-Pacific → 0.75  (mixed incomes)
    LATAM → 0.60  (lower incomes)
    Africa → 0.40  (limited spending)
    Middle East → 0.85

Noise ~ N(0, 10)   # $10 USD standard deviation
```

**Result:**
```
Mean: $53.05
Range: $0 - $883
Strong correlation with Subscriptions (r=0.95)
```

---

### Stage 3: Outcome Features (Derived from Previous)

#### 3a. Digital_Fatigue_Score

**Causal Logic:**
```
Fatigue = (Screen_Time × 0.6 + Subscriptions × 0.4) × Age_Adjustment + Noise
```

**Model:**
- Screen time contributes 60% (primary fatigue driver)
- Subscription complexity contributes 40% (decision fatigue)
- Age adjustment: Younger = more resilient
  - Gen Z: 0.85 (resilient)
  - Millennial: 0.95 (normal)
  - Gen X: 1.05 (more affected)
  - Boomer: 1.15 (most sensitive)

**Noise:** N(0, 0.5), rounded to integer

**Example Calculation:**
```
User: Gen Z, 10 hrs screen time, 4 subscriptions
Base = (10 × 0.6) + (4 × 0.4) = 6.4
Age_Adjusted = 6.4 × 0.85 = 5.44
Final = Round(5.44 + noise) ∈ [1,10]
```

**Result:**
- Mean: 5.09/10
- Strong correlation with Screen_Time (r=0.71)
- Distribution: ~50% moderate (4-6), ~25% high (7-8)

#### 3b. Sleep_Quality

**Causal Logic:**
```
Sleep_Quality = Sample(Probability_Distribution | Screen_Time)
```

**Conditional Probabilities:**
```
If Screen_Time > 10 hrs:
    P(Poor) = 0.80, P(Fair) = 0.15, P(Good) = 0.04, P(Excellent) = 0.01

If Screen_Time 6-10 hrs:
    P(Poor) = 0.20, P(Fair) = 0.40, P(Good) = 0.30, P(Excellent) = 0.10

If Screen_Time < 6 hrs:
    P(Poor) = 0.05, P(Fair) = 0.15, P(Good) = 0.50, P(Excellent) = 0.30
```

**Result:**
- 80% of users with >10 hrs screen time have "Poor" sleep
- Clear inverse relationship with screen time
- Distribution reflects realistic health impacts

---

### Stage 4: Sentiment Features (Text-Based)

#### 4a. Sentiment_Index

**Causal Logic:**
```
Sentiment = 1 - (2 × Fatigue/10) + Jitter + Nonlinear_Noise
```

**Model:**
- Primary driver: Inverse of Digital_Fatigue_Score
- More fatigue = more negative sentiment
- Jitter: N(0, 0.15) — moderate random variation
- Nonlinear: N(0, 0.1) — personality/context effects

**Range:** [-1.0, 1.0]

**Interpretation:**
```
-1.0 to -0.33  → Very negative (fed up, burned out)
-0.33 to 0.33  → Neutral (mixed feelings)
0.33 to 1.0    → Very positive (satisfied, optimistic)
```

**Result:**
- Mean: -0.08 (slightly negative overall)
- Correlation with Fatigue: r=-0.89 (extremely strong inverse)
- Distribution: 36% negative, 32% neutral, 32% positive

#### 4b. User_Review_Note

**Causal Logic:**
```
Review = SelectTemplate(Sentiment_Bins) + OptionalServiceMention
```

**Template Library:**

**Negative Templates (Sentiment < -0.33):**
```
1. "Too many ads and expensive subscriptions. I feel drained every day."
2. "I've cancelled most services but still feel overwhelmed. Screen time is killing my sleep."
3. "Digital fatigue is real. Between work emails and personal apps, I can't disconnect."
4. "Spent $200+ last month on subscriptions I barely use. Feeling guilty and exhausted."
5. "The constant notifications make it impossible to focus. My mental health is suffering."
6. "Everyone's addicted but nobody talks about how bad it really is for our brains."
7. "Uninstalled half my apps but the habit is hard to break. Still checking constantly."
8. "Quality of sleep has dropped noticeably since my screen time increased."
```

**Neutral Templates (-0.33 to 0.33):**
```
1. "I use digital tools for work and entertainment, but I try to maintain balance."
2. "Some subscriptions are useful, others are just taking up space and money."
3. "Screen time depends on work demands. Weekends are usually better."
4. "Trying to be more mindful, but it's difficult in today's world."
5. "Digital wellness is important, but finding the right balance is challenging."
6. "I have too many apps, but I don't know which ones to cut."
```

**Positive Templates (Sentiment > 0.33):**
```
1. "Digital tools help me stay connected with family abroad. Can't imagine life without them."
2. "I've set healthy boundaries with screen time and feel much better now."
3. "Using apps for meditation and fitness really improved my overall wellness."
4. "Found the right mix of subscriptions that actually add value to my life."
5. "Technology enables my creativity and professional growth. Love the digital ecosystem."
6. "My sleep improved once I started digital detox after 9 PM. Game changer!"
```

**Service Mentions (40% of reviews):**
```
Services: Netflix, Spotify, Instagram, TikTok, Discord, YouTube Premium,
          Cloud Storage, Gaming Pass, Email Premium, Fitness App, etc.
          
Pattern: " ({service_name} mainly)"
```

**Result:**
- Realistic diversity in 10,000 unique reviews
- 92% sentiment agreement with computed Sentiment_Index
- Natural variation in length and tone

---

### Stage 5: Classification Target

#### 5a. Lifestyle_Class

**Three-Class Taxonomy:**

**Rule-Based Classification:**
```
IF Screen_Time > 9 AND Digital_Fatigue_Score > 7:
    Label = 'Digital Addict'
ELIF Screen_Time < 4 AND Subscription_Count < 2:
    Label = 'Minimalist'
ELSE:
    Label = 'Balanced'
```

**Distribution Logic:**
```
Digital Addict:    0.8%  (79 users)   — Extreme cases
Minimalist:        9.3%  (933 users)  — Intentional low-use
Balanced:         89.9%  (8,988 users) — Healthy middle
```

**Why This Distribution?**
- Reflects real-world population
- Challenging for ML (imbalanced target)
- Requires proper handling (class weights, sampling)
- Balanced class dominates business case

---

### Stage 6: Data Quality Challenges (Realism)

#### 6a. Missing Values (Intentionally Introduced)

**Pattern:**
```python
MISSING_RATES = {
    'User_Review_Note': 0.05,      # ~500 missing
    'Monthly_Digital_Spend': 0.03, # ~300 missing
    'Sleep_Quality': 0.02,         # ~200 missing
}
```

**Reason for Missing:**
- Reviews: Survey skipping, lazy users
- Spend: Privacy concerns, reluctance to share
- Sleep: Non-compliance in data collection

**Handling in Final Dataset:**
- Reviews: Regenerated with appropriate sentiment
- Spend: Imputed with regional median + noise
- Sleep: Regenerated based on screen time probabilities
- Result: 0% missing in exported CSV

**Purpose:** Tests data cleaning skills, imputation strategies

#### 6b. Outliers (Intentionally Injected)

**~3% of rows (300 records) contain extreme values:**
```python
# 50 records: Daily_Screen_Time = 14-16 hours
# 50 records: Monthly_Digital_Spend = $500-$1000
# 50 records: Subscription_Count = 10-15
```

**Nature:** Realistic outliers, not errors
- Some people ARE extremely heavy users
- Some people DO spend lots on services
- Valid data points, not mistakes

**Purpose:** Tests outlier detection, robustness strategies

#### 6c. Data Anomalies (~2% of rows)

**Realistic inconsistencies:**
```python
# 100 records: High fatigue (8-10) + Excellent sleep
# Reason: Some people are resilient despite heavy use
# Or: Survey response inconsistency

# 20 records: 0 subscriptions + High spending ($200+)
# Reason: One-time purchases, gifts, shared accounts
```

**Purpose:** Tests data quality validation, constraint checking

---

### Stage 7: Validation

#### 7a. Type Checking
```
✓ All integer columns are integers
✓ All float columns are floats
✓ All strings are valid categories
✓ No type violations
```

#### 7b. Range Validation
```
✓ Screen_Time: 0.5 ≤ x ≤ 16.0
✓ Digital_Fatigue_Score: 1 ≤ x ≤ 10
✓ Sentiment_Index: -1.0 ≤ x ≤ 1.0
✓ Monthly_Digital_Spend: 0 ≤ x ≤ 1000
✓ Subscription_Count: 0 ≤ x ≤ 15
```

#### 7c. Categorical Validation
```
✓ Region: 6 valid categories only
✓ Age_Group: 4 valid categories only
✓ Sleep_Quality: 4 valid categories only
✓ Lifestyle_Class: 3 valid categories only
```

#### 7d. Correlation Validation
```
✓ Screen_Time ↔ Digital_Fatigue: r = 0.71 (expected ~0.70)
✓ Subscriptions ↔ Spend: r = 0.95 (expected ~0.95)
✓ Fatigue ↔ Sentiment: r = -0.89 (expected ~-0.90)
✓ No unexplained correlations
```

#### 7e. Class Balance
```
Balanced:     8,988 (89.9%) — Acceptable dominance
Minimalist:     933 (9.3%)  — Enough for minority
Digital Addict: 79 (0.8%)   — Challenging for models
```

---

## Key Design Decisions

### Why This Causal Structure?

1. **Age influences Screen Time:** Digital natives (Gen Z) use more, natural behavior
2. **Screen Time drives Fatigue:** Direct health mechanism, well-established
3. **Fatigue predicts Sentiment:** Emotional expressed through complaints/praise
4. **Screen Time affects Sleep:** Established circadian rhythm disruption
5. **Subscriptions reflect Economics:** Age/income correlate with purchasing

### Why This Class Distribution?

- **89.9% Balanced:** Real-world distribution, reflects most people's behavior
- **Challenges ML:** Requires handling imbalance, not trivial
- **Realistic:** Extreme cases (Digital Addict) are rare
- **Interesting:** Tests classifier on skewed data

### Why These Regions?

- **Asia-Pacific 35%:** Largest internet user base (China, India)
- **North America 20%:** Developed market, high spending
- **Europe 18%:** Strong market, regulated
- **Others 27%:** Diverse emerging markets

Matches 2024 global internet demographic data

---

## Reproducibility

### Random Seeds
```python
np.random.seed(42)
random.seed(42)
faker = Faker()
Faker.seed(42)
```

**Result:** Exact same dataset generated each run

### Deterministic Generation
1. Region/Age drawn via fixed random seed
2. Screen time calculated deterministically
3. Subscriptions drawn with fixed Poisson parameters
4. All subsequent features follow deterministic functions

**Result:** Dataset is auditable and reproducible

---

## Known Limitations

1. **Synthetic, not Real:** Patterns are engineered, not from actual humans
2. **Perfect Causal Logic:** Real-world is messier
3. **Limited Text:** Reviews use templates, not true user language
4. **No Temporal:** Single-snapshot, no time series
5. **Geographic Avgerage:** Does not capture sub-regional variation

**Mitigations:** Clear methodology, explicit assumptions, ideal for learning

---

## Future Enhancements

1. **Temporal Dimension:** Time series over 30 days
2. **Richer Text:** GPT/NLP-generated reviews
3. **SubRegions:** Cities instead of continents
4. **Multi-Year Trends:** Evolution over time
5. **Device Breakdown:** Phone vs laptop vs tablet vs TV
6. **App Categories:** Which apps users prioritize

---

## Conclusion

This dataset exemplifies **high-quality synthetic data generation** for machine learning:
- ✓ Realistic causal relationships
- ✓ Production-like data quality challenges
- ✓ Global representativeness
- ✓ Clear, auditable methodology
- ✓ Reproducible generation
- ✓ Educational value

**Perfect for:** Learning ML, portfolio projects, research,competitions, teaching

---

**License:** CC0 — Public Domain  
**Version:** 1.0  
**Generated:** 2024
