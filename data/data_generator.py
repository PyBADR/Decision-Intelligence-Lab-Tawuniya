"""
Sample Data Generator for Decision Intelligence Lab (Tawuniya)
Generates realistic insurance data for Saudi Arabian market
"""
import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import random
import json
import os
from typing import List, Dict, Any

# Saudi regions and cities
SAUDI_REGIONS = [
    "Riyadh", "Makkah", "Eastern Province", "Asir", "Jazan",
    "Medina", "Al-Qassim", "Tabuk", "Hail", "Northern Borders",
    "Al-Jouf", "Al Bahah", "Najran"
]

SAUDI_CITIES = {
    "Riyadh": ["Riyadh", "Diriyah", "Al Kharj"],
    "Makkah": ["Makkah", "Jeddah", "Taif"],
    "Eastern Province": ["Dammam", "Khobar", "Dhahran", "Jubail", "Al Ahsa"],
    "Asir": ["Abha", "Khamis Mushait"],
    "Jazan": ["Jazan", "Sabya"],
    "Medina": ["Medina", "Yanbu"],
    "Al-Qassim": ["Buraidah", "Unaizah"],
    "Tabuk": ["Tabuk"],
    "Hail": ["Hail"],
    "Northern Borders": ["Arar"],
    "Al-Jouf": ["Sakaka"],
    "Al Bahah": ["Al Bahah"],
    "Najran": ["Najran"]
}

POLICY_TYPES = ["Health", "Motor", "Property", "Travel", "Life"]
RISK_CATEGORIES = ["Low", "Medium", "High"]
CUSTOMER_SEGMENTS = ["Individual", "Corporate", "SME", "Government"]
GENDERS = ["Male", "Female"]
CLAIM_STATUSES = ["Approved", "Pending", "Rejected", "Processing"]
CLAIM_TYPES = ["Medical", "Accident", "Theft", "Natural Disaster", "Fire", "Other"]

np.random.seed(42)


def generate_customer_id() -> str:
    """Generate unique customer ID"""
    return f"TWN-{random.randint(100000, 999999)}"


def generate_policy_id() -> str:
    """Generate unique policy ID"""
    return f"POL-{random.randint(1000000, 9999999)}"


def generate_claim_id() -> str:
    """Generate unique claim ID"""
    return f"CLM-{random.randint(1000000, 9999999)}"


def generate_insurance_policies(n_records: int = 800) -> pd.DataFrame:
    """
    Generate synthetic insurance policy data
    
    Args:
        n_records: Number of records to generate
    
    Returns:
        DataFrame with insurance policy data
    """
    data = []
    
    for i in range(n_records):
        region = random.choice(SAUDI_REGIONS)
        city = random.choice(SAUDI_CITIES.get(region, [region]))
        policy_type = random.choice(POLICY_TYPES)
        
        # Premium based on policy type
        premium_ranges = {
            "Health": (2000, 50000),
            "Motor": (1000, 15000),
            "Property": (5000, 100000),
            "Travel": (100, 2000),
            "Life": (3000, 80000)
        }
        min_premium, max_premium = premium_ranges[policy_type]
        premium = round(np.random.uniform(min_premium, max_premium), 2)
        
        # Age distribution
        age = int(np.random.normal(42, 15))
        age = max(18, min(89, age))
        
        # Risk category based on age and policy type
        if age > 60 or policy_type in ["Health", "Life"]:
            risk_weights = [0.2, 0.4, 0.4]
        else:
            risk_weights = [0.5, 0.35, 0.15]
        risk_category = random.choices(RISK_CATEGORIES, weights=risk_weights)[0]
        
        # Dates
        issue_date = datetime(2020, 1, 1) + timedelta(days=random.randint(0, 1800))
        expiry_date = issue_date + timedelta(days=365)
        
        data.append({
            "policy_id": generate_policy_id(),
            "customer_id": generate_customer_id(),
            "policy_type": policy_type,
            "region": region,
            "city": city,
            "premium_amount": premium,
            "risk_category": risk_category,
            "customer_segment": random.choice(CUSTOMER_SEGMENTS),
            "issue_date": issue_date.strftime("%Y-%m-%d"),
            "expiry_date": expiry_date.strftime("%Y-%m-%d"),
            "customer_age": age,
            "gender": random.choice(GENDERS),
            "is_active": random.choice([True, True, True, False]),  # 75% active
            "renewal_count": random.randint(0, 5),
            "customer_satisfaction": round(random.uniform(3.0, 5.0), 1)
        })
    
    return pd.DataFrame(data)


def generate_claims_data(n_records: int = 800, policies_df: pd.DataFrame = None) -> pd.DataFrame:
    """
    Generate synthetic claims data
    
    Args:
        n_records: Number of records to generate
        policies_df: Optional policies DataFrame to link claims
    
    Returns:
        DataFrame with claims data
    """
    data = []
    
    for i in range(n_records):
        region = random.choice(SAUDI_REGIONS)
        claim_type = random.choice(CLAIM_TYPES)
        
        # Claim amount based on type
        claim_ranges = {
            "Medical": (500, 100000),
            "Accident": (1000, 50000),
            "Theft": (2000, 80000),
            "Natural Disaster": (5000, 200000),
            "Fire": (10000, 500000),
            "Other": (500, 20000)
        }
        min_claim, max_claim = claim_ranges[claim_type]
        claim_amount = round(np.random.lognormal(np.log(min_claim + max_claim) / 2, 0.5), 2)
        claim_amount = max(min_claim, min(max_claim, claim_amount))
        
        # Status with realistic distribution
        status = random.choices(
            CLAIM_STATUSES,
            weights=[0.6, 0.2, 0.1, 0.1]  # 60% approved, 20% pending, etc.
        )[0]
        
        # Dates
        claim_date = datetime(2020, 1, 1) + timedelta(days=random.randint(0, 1800))
        processing_days = random.randint(1, 45) if status != "Pending" else None
        approval_date = claim_date + timedelta(days=processing_days) if processing_days else None
        
        # Fraud flag (5% fraud rate)
        fraud_flag = random.random() < 0.05
        fraud_score = round(random.uniform(0.6, 0.95), 2) if fraud_flag else round(random.uniform(0.01, 0.3), 2)
        
        data.append({
            "claim_id": generate_claim_id(),
            "policy_id": generate_policy_id(),
            "customer_id": generate_customer_id(),
            "claim_amount": claim_amount,
            "claim_type": claim_type,
            "claim_date": claim_date.strftime("%Y-%m-%d"),
            "status": status,
            "approval_date": approval_date.strftime("%Y-%m-%d") if approval_date else None,
            "processing_days": processing_days,
            "region": region,
            "fraud_flag": fraud_flag,
            "fraud_score": fraud_score,
            "adjuster_notes": "Claim processed" if status == "Approved" else "Under review"
        })
    
    return pd.DataFrame(data)


def generate_health_metrics(n_records: int = 800) -> pd.DataFrame:
    """
    Generate synthetic health metrics data
    
    Args:
        n_records: Number of records to generate
    
    Returns:
        DataFrame with health metrics data
    """
    data = []
    
    risk_factors_list = [
        "Diabetes", "Hypertension", "Heart Disease", "Obesity",
        "Smoking", "High Cholesterol", "Asthma", "None"
    ]
    
    for i in range(n_records):
        region = random.choice(SAUDI_REGIONS)
        
        # BMI distribution
        bmi = round(np.random.normal(27, 5), 1)
        bmi = max(16, min(45, bmi))
        
        # Health score (0-100)
        health_score = int(np.random.normal(70, 15))
        health_score = max(20, min(100, health_score))
        
        # Risk factors based on health score
        n_risk_factors = max(0, int((100 - health_score) / 20))
        risk_factors = random.sample(risk_factors_list[:-1], min(n_risk_factors, 4)) if n_risk_factors > 0 else ["None"]
        
        # Hospital visits
        hospital_visits = int(np.random.poisson(2))
        
        # Chronic conditions
        chronic_conditions = len([r for r in risk_factors if r in ["Diabetes", "Hypertension", "Heart Disease", "Asthma"]])
        
        # Age
        age = int(np.random.normal(45, 18))
        age = max(18, min(89, age))
        
        data.append({
            "record_id": i + 1,
            "customer_id": generate_customer_id(),
            "bmi": bmi,
            "health_score": health_score,
            "risk_factors": ", ".join(risk_factors),
            "hospital_visits": hospital_visits,
            "chronic_conditions": chronic_conditions,
            "region": region,
            "age": age,
            "gender": random.choice(GENDERS),
            "last_checkup": (datetime.now() - timedelta(days=random.randint(30, 365))).strftime("%Y-%m-%d"),
            "insurance_tier": random.choice(["Basic", "Standard", "Premium", "VIP"])
        })
    
    return pd.DataFrame(data)


def generate_all_sample_data(output_dir: str = "data") -> Dict[str, pd.DataFrame]:
    """
    Generate all sample datasets and save to CSV files
    
    Args:
        output_dir: Directory to save CSV files
    
    Returns:
        Dictionary of DataFrames
    """
    print("Generating Tawuniya Insurance sample data...")
    
    # Generate data
    policies_df = generate_insurance_policies(800)
    claims_df = generate_claims_data(800)
    health_df = generate_health_metrics(800)
    
    # Create output directory if needed
    os.makedirs(output_dir, exist_ok=True)
    
    # Save to CSV
    policies_df.to_csv(os.path.join(output_dir, "sample_insurance_policies.csv"), index=False)
    claims_df.to_csv(os.path.join(output_dir, "sample_claims_data.csv"), index=False)
    health_df.to_csv(os.path.join(output_dir, "sample_health_metrics.csv"), index=False)
    
    print(f"Generated {len(policies_df)} insurance policies")
    print(f"Generated {len(claims_df)} claims records")
    print(f"Generated {len(health_df)} health metrics records")
    print(f"Data saved to {output_dir}/")
    
    return {
        "policies": policies_df,
        "claims": claims_df,
        "health": health_df
    }


def generate_regions_json(output_dir: str = "data") -> None:
    """Generate Saudi regions JSON file"""
    regions_data = [
        {"name": "Riyadh", "name_ar": "الرياض", "code": "RUH", "population": 8000000, "lat": 24.7136, "lon": 46.6753},
        {"name": "Makkah", "name_ar": "مكة المكرمة", "code": "MKH", "population": 9000000, "lat": 21.3891, "lon": 39.8579},
        {"name": "Eastern Province", "name_ar": "المنطقة الشرقية", "code": "DMM", "population": 5000000, "lat": 26.4207, "lon": 50.0888},
        {"name": "Asir", "name_ar": "عسير", "code": "AHB", "population": 2200000, "lat": 18.2164, "lon": 42.5053},
        {"name": "Jazan", "name_ar": "جازان", "code": "GIZ", "population": 1600000, "lat": 16.8892, "lon": 42.5611},
        {"name": "Medina", "name_ar": "المدينة المنورة", "code": "MED", "population": 2100000, "lat": 24.5247, "lon": 39.5692},
        {"name": "Al-Qassim", "name_ar": "القصيم", "code": "QAS", "population": 1400000, "lat": 26.3260, "lon": 43.9750},
        {"name": "Tabuk", "name_ar": "تبوك", "code": "TUU", "population": 900000, "lat": 28.3838, "lon": 36.5550},
        {"name": "Hail", "name_ar": "حائل", "code": "HAS", "population": 700000, "lat": 27.5114, "lon": 41.7208},
        {"name": "Northern Borders", "name_ar": "الحدود الشمالية", "code": "RAE", "population": 400000, "lat": 30.9753, "lon": 41.0381},
        {"name": "Al-Jouf", "name_ar": "الجوف", "code": "AJF", "population": 500000, "lat": 29.8868, "lon": 40.1988},
        {"name": "Al Bahah", "name_ar": "الباحة", "code": "ABT", "population": 500000, "lat": 20.0129, "lon": 41.4677},
        {"name": "Najran", "name_ar": "نجران", "code": "EAM", "population": 600000, "lat": 17.4933, "lon": 44.1277}
    ]
    
    with open(os.path.join(output_dir, "tawuniya_regions.json"), "w", encoding="utf-8") as f:
        json.dump(regions_data, f, ensure_ascii=False, indent=2)
    
    print(f"Generated regions JSON with {len(regions_data)} Saudi regions")


if __name__ == "__main__":
    # Generate all sample data
    data = generate_all_sample_data()
    generate_regions_json()
    print("\nSample data generation complete!")
