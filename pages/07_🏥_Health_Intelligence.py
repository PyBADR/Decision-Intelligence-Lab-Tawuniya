"""
🏥 Health Intelligence - Tawuniya Decision Intelligence Lab
Health metrics analysis and risk assessment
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

st.set_page_config(page_title="Health Intelligence | Tawuniya", page_icon="🏥", layout="wide")

if 'authenticated' not in st.session_state or not st.session_state['authenticated']:
    st.warning("Please login from the main page")
    st.stop()

st.markdown("""
<div style="background: linear-gradient(135deg, #1B4B8C 0%, #2C5AA0 100%); padding: 1.5rem; border-radius: 10px; margin-bottom: 1.5rem;">
    <h1 style="color: white; margin: 0;">🏥 Health Intelligence</h1>
    <p style="color: rgba(255,255,255,0.9); margin: 0.5rem 0 0 0;">Population health analytics and risk assessment</p>
</div>
""", unsafe_allow_html=True)

@st.cache_data(ttl=3600)
def load_health_data():
    np.random.seed(47)
    n = 800
    regions = TawuniyaSettings.SAUDI_REGIONS
    
    df = pd.DataFrame({
        'customer_id': [f'CUS-{i:05d}' for i in range(1, n + 1)],
        'region': np.random.choice(regions, n),
        'age': np.random.randint(18, 75, n),
        'gender': np.random.choice(['Male', 'Female'], n, p=[0.55, 0.45]),
        'bmi': np.random.normal(27, 5, n).clip(16, 45).round(1),
        'health_score': np.random.randint(40, 100, n),
        'hospital_visits': np.random.poisson(2, n),
        'chronic_conditions': np.random.poisson(0.8, n),
        'smoker': np.random.choice([True, False], n, p=[0.18, 0.82]),
        'diabetic': np.random.choice([True, False], n, p=[0.15, 0.85]),
        'hypertension': np.random.choice([True, False], n, p=[0.20, 0.80]),
        'exercise_freq': np.random.choice(['Never', 'Rarely', 'Sometimes', 'Often', 'Daily'], n),
        'annual_cost': np.random.exponential(8000, n).round(2)
    })
    
    # BMI Categories
    df['bmi_category'] = pd.cut(df['bmi'], bins=[0, 18.5, 25, 30, 100], 
                                 labels=['Underweight', 'Normal', 'Overweight', 'Obese'])
    
    # Risk Level
    df['risk_level'] = pd.cut(df['health_score'], bins=[0, 50, 70, 100], 
                               labels=['High', 'Medium', 'Low'])
    
    return df

df = load_health_data()

# Sidebar Filters
with st.sidebar:
    st.markdown("### 🔍 Filters")
    selected_region = st.multiselect("Region", df['region'].unique(), default=df['region'].unique()[:5])
    age_range = st.slider("Age Range", 18, 75, (18, 75))
    selected_risk = st.multiselect("Risk Level", ['High', 'Medium', 'Low'], default=['High', 'Medium', 'Low'])

filtered_df = df[
    (df['region'].isin(selected_region)) &
    (df['age'] >= age_range[0]) & (df['age'] <= age_range[1]) &
    (df['risk_level'].isin(selected_risk))
]

# Health KPIs
st.markdown("### 📊 Population Health KPIs")
col1, col2, col3, col4, col5, col6 = st.columns(6)

with col1:
    st.metric("Total Members", f"{len(filtered_df):,}")
with col2:
    avg_health = filtered_df['health_score'].mean()
    st.metric("Avg Health Score", f"{avg_health:.1f}", "+2.3")
with col3:
    high_risk = (filtered_df['risk_level'] == 'High').mean() * 100
    st.metric("High Risk %", f"{high_risk:.1f}%", "-1.5%")
with col4:
    avg_bmi = filtered_df['bmi'].mean()
    st.metric("Avg BMI", f"{avg_bmi:.1f}")
with col5:
    smoker_pct = filtered_df['smoker'].mean() * 100
    st.metric("Smoker %", f"{smoker_pct:.1f}%", "-0.8%")
with col6:
    avg_cost = filtered_df['annual_cost'].mean()
    st.metric("Avg Annual Cost", f"SAR {avg_cost:,.0f}")

st.markdown("---")

# Charts Row 1
col1, col2, col3 = st.columns(3)

with col1:
    st.markdown("### 📊 BMI Distribution")
    bmi_counts = filtered_df['bmi_category'].value_counts()
    colors = {'Underweight': '#3498DB', 'Normal': '#00A651', 'Overweight': '#FF6B35', 'Obese': '#DC3545'}
    fig = px.pie(values=bmi_counts.values, names=bmi_counts.index, hole=0.4,
                 color=bmi_counts.index, color_discrete_map=colors)
    fig.update_layout(height=350)
    st.plotly_chart(fig, use_container_width=True)

with col2:
    st.markdown("### 🎯 Risk Level Distribution")
    risk_counts = filtered_df['risk_level'].value_counts()
    colors = {'High': '#DC3545', 'Medium': '#FF6B35', 'Low': '#00A651'}
    fig = px.pie(values=risk_counts.values, names=risk_counts.index, hole=0.4,
                 color=risk_counts.index, color_discrete_map=colors)
    fig.update_layout(height=350)
    st.plotly_chart(fig, use_container_width=True)

with col3:
    st.markdown("### 🚨 Chronic Conditions")
    conditions = pd.DataFrame({
        'Condition': ['Diabetes', 'Hypertension', 'Smoker'],
        'Percentage': [
            filtered_df['diabetic'].mean() * 100,
            filtered_df['hypertension'].mean() * 100,
            filtered_df['smoker'].mean() * 100
        ]
    })
    fig = px.bar(conditions, x='Condition', y='Percentage', color='Condition',
                 color_discrete_sequence=['#1B4B8C', '#FF6B35', '#DC3545'])
    fig.update_layout(height=350, showlegend=False)
    st.plotly_chart(fig, use_container_width=True)

# Charts Row 2
col1, col2 = st.columns(2)

with col1:
    st.markdown("### 🌍 Regional Health Scores")
    regional = filtered_df.groupby('region').agg({
        'health_score': 'mean',
        'customer_id': 'count'
    }).round(1).reset_index()
    regional.columns = ['Region', 'Avg Health Score', 'Members']
    regional = regional.sort_values('Avg Health Score', ascending=True)
    
    fig = px.bar(regional, x='Avg Health Score', y='Region', orientation='h',
                 color='Avg Health Score', color_continuous_scale=['#DC3545', '#FF6B35', '#00A651'])
    fig.update_layout(height=400)
    st.plotly_chart(fig, use_container_width=True)

with col2:
    st.markdown("### 💰 Cost by Risk Level")
    cost_by_risk = filtered_df.groupby('risk_level')['annual_cost'].mean().reset_index()
    cost_by_risk.columns = ['Risk Level', 'Avg Annual Cost']
    
    fig = px.bar(cost_by_risk, x='Risk Level', y='Avg Annual Cost',
                 color='Risk Level', color_discrete_map={'High': '#DC3545', 'Medium': '#FF6B35', 'Low': '#00A651'})
    fig.update_layout(height=400)
    st.plotly_chart(fig, use_container_width=True)

# Age vs Health Score
st.markdown("### 📈 Age vs Health Score Analysis")
fig = px.scatter(filtered_df, x='age', y='health_score', color='risk_level',
                 size='annual_cost', hover_data=['bmi', 'chronic_conditions'],
                 color_discrete_map={'High': '#DC3545', 'Medium': '#FF6B35', 'Low': '#00A651'})
fig.update_layout(height=450)
st.plotly_chart(fig, use_container_width=True)

# High Risk Members Table
st.markdown("### ⚠️ High Risk Members")
high_risk_df = filtered_df[filtered_df['risk_level'] == 'High'].sort_values('health_score')
st.dataframe(
    high_risk_df[['customer_id', 'region', 'age', 'gender', 'bmi', 'health_score', 
                  'chronic_conditions', 'smoker', 'diabetic', 'annual_cost']].head(20),
    use_container_width=True,
    hide_index=True
)

# Export
st.markdown("---")
col1, col2, col3 = st.columns([1, 1, 2])
with col1:
    csv = filtered_df.to_csv(index=False)
    st.download_button("📥 Export Health Data", csv, f"health_data_{datetime.now().strftime('%Y%m%d')}.csv", "text/csv")
