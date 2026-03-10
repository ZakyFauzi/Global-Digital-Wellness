#!/usr/bin/env python3
"""
Global Digital Wellness & Subscription Fatigue - Synthetic Dataset Generator
Generates a realistic 10,000-row dataset for international machine learning competitions
"""

import pandas as pd
import numpy as np
from faker import Faker
import random
import warnings
import matplotlib.pyplot as plt
import seaborn as sns
from datetime import datetime
import os

warnings.filterwarnings('ignore')

# ============================================================================
# SECTION 1: ENVIRONMENT SETUP
# ============================================================================
print("\n" + "="*80)
print("GLOBAL DIGITAL WELLNESS DATASET GENERATOR")
print("="*80)

# Set random seeds for reproducibility
np.random.seed(42)
random.seed(42)
faker = Faker()
Faker.seed(42)

print(f"✓ Libraries imported successfully")
print(f"✓ Pandas version: {pd.__version__}")
print(f"✓ NumPy version: {np.__version__}")

# ============================================================================
# SECTION 2: CONFIGURATION
# ============================================================================
N_ROWS = 10000
OUTPUT_DIR = r'c:\ZAKY\s1-telu\sem4\MACHINE LEARNING\Global Digital Wellness'

# Global regions distribution (realistic global internet penetration)
REGIONS = {
    'North America': 0.20,
    'Europe': 0.18,
    'Asia-Pacific': 0.35,
    'LATAM': 0.12,
    'Africa': 0.08,
    'Middle East': 0.07
}

# Age groups distribution
AGE_GROUPS = {
    'Gen Z (18-24)': 0.22,
    'Millennial (25-40)': 0.35,
    'Gen X (41-56)': 0.28,
    'Boomer (57+)': 0.15
}

SLEEP_QUALITIES = ['Poor', 'Fair', 'Good', 'Excellent']
LIFESTYLE_CLASSES = ['Digital Addict', 'Balanced', 'Minimalist']

# Age group screen time baseline (hours per day)
AGE_SCREEN_TIME_BASELINE = {
    'Gen Z (18-24)': 8.5,
    'Millennial (25-40)': 6.5,
    'Gen X (41-56)': 4.5,
    'Boomer (57+)': 2.5
}

# Region screen time multiplier
REGION_MULTIPLIER = {
    'North America': 1.15,
    'Europe': 1.10,
    'Asia-Pacific': 1.20,
    'LATAM': 0.95,
    'Africa': 0.85,
    'Middle East': 0.90
}

# Region spend multiplier
REGION_SPEND_MULTIPLIER = {
    'North America': 1.20,
    'Europe': 1.10,
    'Asia-Pacific': 0.75,
    'LATAM': 0.60,
    'Africa': 0.40,
    'Middle East': 0.85
}

print(f"✓ Configuration loaded for {N_ROWS:,} rows")
print(f"✓ {len(REGIONS)} regions, {len(AGE_GROUPS)} age groups")

# ============================================================================
# SECTION 3: GENERATE ROOT FEATURES
# ============================================================================
print(f"\n{'='*80}")
print("GENERATING FEATURES")
print(f"{'='*80}\n")

data = {
    'User_ID': list(range(1, N_ROWS + 1)),
    'Region': np.random.choice(list(REGIONS.keys()), N_ROWS, p=list(REGIONS.values())),
    'Age_Group': np.random.choice(list(AGE_GROUPS.keys()), N_ROWS, p=list(AGE_GROUPS.values()))
}

df = pd.DataFrame(data)
print(f"✓ Root features generated")

# ============================================================================
# SECTION 4: SIMULATE SCREEN TIME
# ============================================================================
def calculate_screen_time(row):
    baseline = AGE_SCREEN_TIME_BASELINE[row['Age_Group']]
    multiplier = REGION_MULTIPLIER[row['Region']]
    noise = np.random.normal(0, 0.8)
    screen_time = baseline * multiplier + noise
    return np.clip(screen_time, 0.5, 16.0)

df['Daily_Screen_Time'] = df.apply(calculate_screen_time, axis=1).round(2)
print(f"✓ Daily_Screen_Time generated")
print(f"  Mean: {df['Daily_Screen_Time'].mean():.2f} hours")

# ============================================================================
# SECTION 5: SIMULATE SUBSCRIPTIONS AND SPENDING
# ============================================================================
def calculate_subscriptions(age_group):
    base_subs = {
        'Gen Z (18-24)': 2.5,
        'Millennial (25-40)': 4.2,
        'Gen X (41-56)': 3.8,
        'Boomer (57+)': 1.5
    }
    mean = base_subs[age_group]
    noise = np.random.poisson(mean * 0.3)
    count = max(0, int(mean + noise))
    return np.clip(count, 0, 12)

df['Subscription_Count'] = df['Age_Group'].apply(calculate_subscriptions)

def calculate_monthly_spend(row):
    base_price_per_sub = 15
    subs = row['Subscription_Count']
    region_mult = REGION_SPEND_MULTIPLIER[row['Region']]
    noise = np.random.normal(0, 10)
    total_spend = (subs * base_price_per_sub * region_mult) + noise
    return max(0, total_spend)

df['Monthly_Digital_Spend'] = df.apply(calculate_monthly_spend, axis=1).round(2)
print(f"✓ Subscription_Count and Monthly_Digital_Spend generated")

# ============================================================================
# SECTION 6: COMPUTE DIGITAL FATIGUE SCORE
# ============================================================================
def calculate_fatigue_score(row):
    screen_time = row['Daily_Screen_Time']
    subs = row['Subscription_Count']
    age_group = row['Age_Group']
    
    fatigue = (screen_time * 0.6 + subs * 0.4)
    
    age_adjustment = {
        'Gen Z (18-24)': 0.85,
        'Millennial (25-40)': 0.95,
        'Gen X (41-56)': 1.05,
        'Boomer (57+)': 1.15
    }
    fatigue = fatigue * age_adjustment[age_group]
    noise = np.random.normal(0, 0.5)
    fatigue = fatigue + noise
    fatigue = np.clip(fatigue, 1, 10)
    return round(fatigue)

df['Digital_Fatigue_Score'] = df.apply(calculate_fatigue_score, axis=1)
print(f"✓ Digital_Fatigue_Score computed")

# ============================================================================
# SECTION 7: GENERATE SLEEP QUALITY
# ============================================================================
def calculate_sleep_quality(row):
    screen_time = row['Daily_Screen_Time']
    
    if screen_time > 10:
        probabilities = [0.80, 0.15, 0.04, 0.01]
    elif screen_time >= 6:
        probabilities = [0.20, 0.40, 0.30, 0.10]
    else:
        probabilities = [0.05, 0.15, 0.50, 0.30]
    
    return np.random.choice(SLEEP_QUALITIES, p=probabilities)

df['Sleep_Quality'] = df.apply(calculate_sleep_quality, axis=1)
print(f"✓ Sleep_Quality generated")

# ============================================================================
# SECTION 8: GENERATE SENTIMENT INDEX
# ============================================================================
def calculate_sentiment_index(row):
    fatigue = row['Digital_Fatigue_Score']
    fatigue_normalized = (fatigue - 1) / 9
    base_sentiment = 1 - (2 * fatigue_normalized)
    jitter = np.random.normal(0, 0.15)
    sentiment = base_sentiment + jitter
    nonlinear_effect = np.random.normal(0, 0.1)
    sentiment = sentiment + nonlinear_effect
    return np.clip(sentiment, -1.0, 1.0).round(2)

df['Sentiment_Index'] = df.apply(calculate_sentiment_index, axis=1)
print(f"✓ Sentiment_Index generated")

# ============================================================================
# SECTION 9: CREATE USER REVIEW NOTES
# ============================================================================
NEGATIVE_TEMPLATES = [
    "Too many ads and expensive subscriptions. I feel drained every day.",
    "I've cancelled most services but still feel overwhelmed. Screen time is killing my sleep.",
    "Digital fatigue is real. Between work emails and personal apps, I can't disconnect.",
    "Spent $200+ last month on subscriptions I barely use. Feeling guilty and exhausted.",
    "The constant notifications make it impossible to focus. My mental health is suffering.",
    "Everyone's addicted but nobody talks about how bad it really is for our brains.",
    "Uninstalled half my apps but the habit is hard to break. Still checking constantly.",
    "Quality of sleep has dropped noticeably since my screen time increased.",
]

NEUTRAL_TEMPLATES = [
    "I use digital tools for work and entertainment, but I try to maintain balance.",
    "Some subscriptions are useful, others are just taking up space and money.",
    "Screen time depends on work demands. Weekends are usually better.",
    "Trying to be more mindful, but it's difficult in today's world.",
    "Digital wellness is important, but finding the right balance is challenging.",
    "I have too many apps, but I don't know which ones to cut.",
]

POSITIVE_TEMPLATES = [
    "Digital tools help me stay connected with family abroad. Can't imagine life without them.",
    "I've set healthy boundaries with screen time and feel much better now.",
    "Using apps for meditation and fitness really improved my overall wellness.",
    "Found the right mix of subscriptions that actually add value to my life.",
    "Technology enables my creativity and professional growth. Love the digital ecosystem.",
    "My sleep improved once I started digital detox after 9 PM. Game changer!",
]

def generate_review_note(row):
    sentiment = row['Sentiment_Index']
    
    if sentiment < -0.33:
        template = random.choice(NEGATIVE_TEMPLATES)
    elif sentiment > 0.33:
        template = random.choice(POSITIVE_TEMPLATES)
    else:
        template = random.choice(NEUTRAL_TEMPLATES)
    
    services = ['Netflix', 'Spotify', 'Instagram', 'TikTok', 'Discord', 'YouTube Premium',
                'Cloud Storage', 'Gaming Pass', 'Email Premium', 'Fitness App']
    
    if random.random() > 0.6:
        template += f" ({random.choice(services)} mainly)"
    
    return template

df['User_Review_Note'] = df.apply(generate_review_note, axis=1)
print(f"✓ User_Review_Note generated")

# ============================================================================
# SECTION 10: CLASSIFY LIFESTYLE
# ============================================================================
def classify_lifestyle(row):
    screen_time = row['Daily_Screen_Time']
    fatigue = row['Digital_Fatigue_Score']
    subs = row['Subscription_Count']
    
    if screen_time > 9 and fatigue > 7:
        return 'Digital Addict'
    elif screen_time < 4 and subs < 2:
        return 'Minimalist'
    else:
        return 'Balanced'

df['Lifestyle_Class'] = df.apply(classify_lifestyle, axis=1)
print(f"✓ Lifestyle_Class derived")

# ============================================================================
# SECTION 11: INJECT DATA CHALLENGES
# ============================================================================
df_raw = df.copy()

# Add missing values
MISSING_RATES = {
    'User_Review_Note': 0.05,
    'Monthly_Digital_Spend': 0.03,
    'Sleep_Quality': 0.02,
}

for col, rate in MISSING_RATES.items():
    missing_indices = np.random.choice(df_raw.index, size=int(len(df_raw) * rate), replace=False)
    df_raw.loc[missing_indices, col] = np.nan

# Add outliers
outlier_indices = np.random.choice(df_raw.index, size=int(len(df_raw) * 0.03), replace=False)

for idx in outlier_indices[:50]:
    df_raw.loc[idx, 'Daily_Screen_Time'] = np.random.uniform(14, 16)

for idx in outlier_indices[50:100]:
    df_raw.loc[idx, 'Monthly_Digital_Spend'] = np.random.uniform(500, 1000)

for idx in outlier_indices[100:150]:
    df_raw.loc[idx, 'Subscription_Count'] = np.random.randint(10, 15)

print(f"✓ Data challenges injected")

# ============================================================================
# SECTION 12: CLEAN AND FINALIZE
# ============================================================================
df_final = df_raw.drop_duplicates(subset=['User_ID'], keep='first').reset_index(drop=True)

# Handle missing values
for idx in df_final[df_final['User_Review_Note'].isnull()].index:
    df_final.loc[idx, 'User_Review_Note'] = generate_review_note(df_final.loc[idx])

for idx in df_final[df_final['Sleep_Quality'].isnull()].index:
    df_final.loc[idx, 'Sleep_Quality'] = calculate_sleep_quality(df_final.loc[idx])

for region in df_final['Region'].unique():
    region_median = df_final[df_final['Region'] == region]['Monthly_Digital_Spend'].median()
    mask = (df_final['Region'] == region) & (df_final['Monthly_Digital_Spend'].isnull())
    df_final.loc[mask, 'Monthly_Digital_Spend'] = region_median + np.random.normal(0, 5, mask.sum())

print(f"✓ Data cleaned and finalized")

# ============================================================================
# SECTION 13: EXPORT DATASET
# ============================================================================
csv_path = os.path.join(OUTPUT_DIR, 'global_digital_wellness_dataset.csv')
df_final.to_csv(csv_path, index=False, encoding='utf-8')

print(f"\n{'='*80}")
print("DATASET EXPORT")
print(f"{'='*80}")
print(f"\n✓ Dataset exported: {csv_path}")
print(f"  File size: {os.path.getsize(csv_path) / 1024 / 1024:.2f} MB")
print(f"  Rows: {len(df_final):,}, Columns: {len(df_final.columns)}")

# ============================================================================
# SECTION 14: FINAL STATISTICS
# ============================================================================
print(f"\n{'='*80}")
print("FINAL DATASET SUMMARY")
print(f"{'='*80}")

print(f"\n📊 DATASET DIMENSIONS:")
print(f"  • Total Records: {len(df_final):,}")
print(f"  • Total Columns: {len(df_final.columns)}")
print(f"  • Memory Usage: {df_final.memory_usage(deep=True).sum() / 1024 / 1024:.2f} MB")

print(f"\n🌍 GEOGRAPHIC DISTRIBUTION:")
for region, count in df_final['Region'].value_counts().items():
    pct = count / len(df_final) * 100
    print(f"  • {region:.<20} {count:>6} ({pct:>5.1f}%)")

print(f"\n🎯 TARGET VARIABLE DISTRIBUTION:")
for cls in ['Digital Addict', 'Balanced', 'Minimalist']:
    count = (df_final['Lifestyle_Class'] == cls).sum()
    pct = count / len(df_final) * 100
    print(f"  • {cls:.<20} {count:>6} ({pct:>5.1f}%)")

print(f"\n📈 KEY METRICS:")
print(f"  • Daily Screen Time (mean): {df_final['Daily_Screen_Time'].mean():.2f} hours")
print(f"  • Digital Fatigue Score (mean): {df_final['Digital_Fatigue_Score'].mean():.2f}/10")
print(f"  • Monthly Digital Spend (mean): ${df_final['Monthly_Digital_Spend'].mean():.2f}")
print(f"  • Subscription Count (mean): {df_final['Subscription_Count'].mean():.2f}")

print(f"\n✅ DATASET GENERATION COMPLETE!")
print(f"{'='*80}\n")

# Sample records
print("SAMPLE RECORDS:\n")
for lifestyle in ['Digital Addict', 'Balanced', 'Minimalist']:
    sample = df_final[df_final['Lifestyle_Class'] == lifestyle].sample(1)
    print(f"{lifestyle.upper()}:")
    for col in ['User_ID', 'Region', 'Age_Group', 'Daily_Screen_Time', 'Digital_Fatigue_Score', 'Lifestyle_Class']:
        print(f"  {col}: {sample[col].values[0]}")
    print()
