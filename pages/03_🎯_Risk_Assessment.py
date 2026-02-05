"""
🎯 Risk Assessment - Tawuniya Decision Intelligence Lab
Risk evaluation and scoring for insurance portfolios
"""

import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
from datetime import datetime
import sys
import os

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from config.tawuniya_settings import TawuniyaSettings

st.set_page_config(page_title="Risk Assessment | Tawuniya", page_icon="🎯", layout="wide")

if 'authenticated' not in st.session_state or not st.session_state['authenticated']:
    st.warning("Please login from the main page")
    st.stop()

st.markdown("""
<div style="background: linear-gradient(135deg, #1B4B8C 0%, #2C5AA0 100%); padding: 1.5rem; border-radius: 10px; margin-bottom: 1.5rem;">
    <h1 style="color: white; margin: 0;">🎯 Risk Assessment</h1>
    <p style="color: rgba(255,255,255,0.9); margin: 0.5rem 0 0 0;">Portfolio risk evaluation and scoring algorithms</p>
</div>
""", unsafe_allow_html=True)

@st.cache_data(ttl=3600)
def load_risk_data():
    np.random.seed(44)
    n = 800
    regions = TawuniyaSettings.SAUDI_REGIONS
    
    df = pd.DataFrame({
        'policy_id': [f'POL-{i:06d}' for i in range(1, n + 1)],
        'customer_id': [f'CUS-{np.random.randint(10000, 99999)}' for _ in range(n)],
        'region': np.random.choice(regions, n),
        'policy_type': np.random.choice(['Health', 'Motor', 'Property', 'Travel'], n),
        'age': np.random.randint(18, 75, n),
        'premium': np.random.uniform(2000, 25000, n).round(2),
        'claims_history': np.random.poisson(1.5, n),
        'credit_score': np.random.randint(300, 850, n),
        'years_as_customer': np.random.randint(0, 20, n),
        'bmi': np.random.normal(26, 5, n).clip(16, 45).round(1),
        'smoker': np.random.choice([True, False], n, p=[0.15, 0.85]),
        'chronic_conditions': np.random.poisson(0.5, n)
    })
    
    # Calculate risk score (0-100)
    df['risk_score'] = (
        (df['age'] / 75 * 20) +
        (df['claims_history'] / 5 * 25) +
        ((850 - df['credit_score']) / 550 * 20) +
        (df['bmi'].apply(lambda x: abs(x - 25) / 20) * 15) +
        (df['smoker'].astype(int) * 10) +
        (df['chronic_conditions'] / 3 * 10)
    ).clip(0, 100).round(1)
    
    df['risk_category'] = pd.cut(df['risk_score'], bins=[0, 33, 66, 100], labels=['Low', 'Medium', 'High'])
    
    return df

df = load_risk_data()

# KPIs
st.markdown("### 📊 Risk Portfolio Overview")
col1, col2, col3, col4, col5 = st.columns(5)

with col1:
    avg_risk = df['risk_score'].mean()
    st.metric("Avg Risk Score", f"{avg_risk:.1f}", "-2.3")
with col2:
    high_risk = (df['risk_category'] == 'High').mean() * 100
    st.metric("High Risk %", f"{high_risk:.1f}%", "-1.5%")
with col3:
    low_risk = (df['risk_category'] == 'Low').mean() * 100
    st.metric("Low Risk %", f"{low_risk:.1f}%", "+2.1%")
with col4:
    smoker_pct = df['smoker'].mean() * 100
    st.metric("Smoker %", f"{smoker_pct:.1f}%", "-0.8%")
with col5:
    avg_claims = df['claims_history'].mean()
    st.metric("Avg Claims History", f"{avg_claims:.1f}", "-0.2")

st.markdown("---")

# Risk Distribution
col1, col2 = st.columns(2)

with col1:
    st.markdown("### 📊 Risk Score Distribution")
    fig = px.histogram(df, x='risk_score', nbins=30, color_discrete_sequence=['#1B4B8C'])
    fig.add_vline(x=33, line_dash="dash", line_color="green", annotation_text="Low/Medium")
    fig.add_vline(x=66, line_dash="dash", line_color="red", annotation_text="Medium/High")
    fig.update_layout(height=400)
    st.plotly_chart(fig, use_container_width=True)

with col2:
    st.markdown("### 🎯 Risk Category Breakdown")
    risk_counts = df['risk_category'].value_counts()
    colors = {'High': '#DC3545', 'Medium': '#FF6B35', 'Low': '#00A651'}
    fig = px.pie(values=risk_counts.values, names=risk_counts.index, hole=0.4,
                 color=risk_counts.index, color_discrete_map=colors)
    fig.update_layout(height=400)
    st.plotly_chart(fig, use_container_width=True)

# Risk by Region
st.markdown("### 🌍 Regional Risk Analysis")
regional_risk = df.groupby('region').agg({
    'risk_score': 'mean',
    'policy_id': 'count'
}).round(2).reset_index()
regional_risk.columns = ['Region', 'Avg Risk Score', 'Policy Count']
regional_risk = regional_risk.sort_values('Avg Risk Score', ascending=False)

fig = px.bar(regional_risk, x='Region', y='Avg Risk Score', color='Avg Risk Score',
             color_continuous_scale=['#00A651', '#FF6B35', '#DC3545'])
fig.update_layout(height=400)
st.plotly_chart(fig, use_container_width=True)

# Risk Factors Analysis
st.markdown("### 🔍 Risk Factor Correlation")
col1, col2 = st.columns(2)

with col1:
    st.markdown("#### Age vs Risk Score")
    fig = px.scatter(df, x='age', y='risk_score', color='risk_category',
                     color_discrete_map={'High': '#DC3545', 'Medium': '#FF6B35', 'Low': '#00A651'})
    fig.update_layout(height=350)
    st.plotly_chart(fig, use_container_width=True)

with col2:
    st.markdown("#### BMI vs Risk Score")
    fig = px.scatter(df, x='bmi', y='risk_score', color='risk_category',
                     color_discrete_map={'High': '#DC3545', 'Medium': '#FF6B35', 'Low': '#00A651'})
    fig.update_layout(height=350)
    st.plotly_chart(fig, use_container_width=True)

# High Risk Policies Table
st.markdown("### ⚠️ High Risk Policies")
high_risk_df = df[df['risk_category'] == 'High'].sort_values('risk_score', ascending=False)
st.dataframe(
    high_risk_df[['policy_id', 'customer_id', 'region', 'policy_type', 'risk_score', 'age', 'claims_history']].head(20),
    use_container_width=True,
    hide_index=True
)

# Export
st.markdown("---")
col1, col2, col3 = st.columns([1, 1, 2])
with col1:
    csv = df.to_csv(index=False)
    st.download_button("📥 Export Risk Data", csv, f"risk_assessment_{datetime.now().strftime('%Y%m%d')}.csv", "text/csv")
