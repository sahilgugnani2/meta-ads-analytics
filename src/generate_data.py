import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import os

np.random.seed(42)

# ── CONFIG ──
N_CAMPAIGNS = 15
N_DAYS = 90
START_DATE = datetime(2025, 1, 1)

campaigns = [
    {"name": "SMB_Retail_Canada", "objective": "Conversions", "audience": "25-45 Business Owners"},
    {"name": "SMB_Food_Canada", "objective": "Traffic", "audience": "18-35 Foodies"},
    {"name": "SMB_Fashion_Toronto", "objective": "Conversions", "audience": "22-40 Fashion Enthusiasts"},
    {"name": "SMB_Tech_Vancouver", "objective": "Lead Generation", "audience": "25-50 Tech Professionals"},
    {"name": "SMB_Health_Ottawa", "objective": "Conversions", "audience": "30-55 Health Conscious"},
    {"name": "SMB_Finance_Montreal", "objective": "Lead Generation", "audience": "28-55 Finance Professionals"},
    {"name": "SMB_Education_Calgary", "objective": "Traffic", "audience": "18-30 Students"},
    {"name": "SMB_Travel_Canada", "objective": "Conversions", "audience": "25-45 Travel Enthusiasts"},
    {"name": "SMB_Automotive_Toronto", "objective": "Lead Generation", "audience": "30-55 Car Buyers"},
    {"name": "SMB_Real_Estate_Vancouver", "objective": "Lead Generation", "audience": "28-50 Home Buyers"},
    {"name": "SMB_Restaurant_Montreal", "objective": "Traffic", "audience": "20-40 Food Lovers"},
    {"name": "SMB_Fitness_Ottawa", "objective": "Conversions", "audience": "20-45 Fitness Enthusiasts"},
    {"name": "SMB_Beauty_Toronto", "objective": "Conversions", "audience": "18-45 Beauty Enthusiasts"},
    {"name": "SMB_Pet_Canada", "objective": "Traffic", "audience": "25-50 Pet Owners"},
    {"name": "SMB_Home_Decor_Calgary", "objective": "Conversions", "audience": "28-55 Homeowners"},
]

records = []

for campaign in campaigns:
    base_spend = np.random.uniform(500, 5000)
    base_ctr = np.random.uniform(0.01, 0.05)
    base_cvr = np.random.uniform(0.02, 0.08)
    base_cpm = np.random.uniform(8, 25)
    roas_factor = np.random.uniform(2.5, 6.0)

    for day in range(N_DAYS):
        date = START_DATE + timedelta(days=day)
        
        # Weekend boost
        weekend_boost = 1.2 if date.weekday() >= 5 else 1.0
        
        # Monthly trend
        month_factor = 1 + (day / N_DAYS) * 0.3
        
        daily_spend = base_spend * weekend_boost * month_factor * np.random.uniform(0.8, 1.2)
        impressions = int((daily_spend / base_cpm) * 1000 * np.random.uniform(0.9, 1.1))
        clicks = int(impressions * base_ctr * np.random.uniform(0.85, 1.15))
        conversions = int(clicks * base_cvr * np.random.uniform(0.8, 1.2))
        revenue = daily_spend * roas_factor * np.random.uniform(0.9, 1.1)
        
        ctr = clicks / impressions if impressions > 0 else 0
        cpc = daily_spend / clicks if clicks > 0 else 0
        cpa = daily_spend / conversions if conversions > 0 else 0
        roas = revenue / daily_spend if daily_spend > 0 else 0
        cpm = (daily_spend / impressions) * 1000 if impressions > 0 else 0

        records.append({
            "date": date.strftime("%Y-%m-%d"),
            "campaign_name": campaign["name"],
            "objective": campaign["objective"],
            "audience": campaign["audience"],
            "spend_usd": round(daily_spend, 2),
            "impressions": impressions,
            "clicks": clicks,
            "conversions": conversions,
            "revenue_usd": round(revenue, 2),
            "ctr": round(ctr, 4),
            "cpc": round(cpc, 2),
            "cpa": round(cpa, 2),
            "roas": round(roas, 2),
            "cpm": round(cpm, 2),
        })

df = pd.DataFrame(records)

os.makedirs("data", exist_ok=True)
df.to_csv("data/meta_ads_data.csv", index=False)

print(f"✅ Dataset generated: {len(df)} rows")
print(f"📅 Date range: {df['date'].min()} to {df['date'].max()}")
print(f"💰 Total spend: ${df['spend_usd'].sum():,.2f}")
print(f"💵 Total revenue: ${df['revenue_usd'].sum():,.2f}")
print(f"📊 Average ROAS: {df['roas'].mean():.2f}x")
print(f"🎯 Average CPA: ${df['cpa'].mean():.2f}")
print(df.head())