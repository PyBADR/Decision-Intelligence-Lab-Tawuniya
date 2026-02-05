"""
🏠 Executive Dashboard - Tawuniya Decision Intelligence Lab
Main dashboard for executive-level insurance analytics
"""

import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
from datetime import datetime, timedelta
import sys
import os

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from config.tawuniya_settings import TawuniyaSettings

st.set_page_config(page_title="Executive Dashboard | Tawuniya", page_icon="🏠", layout="wide")

# Check authentication
if 'authenticated' not in st.session_state or not st.session_state['authenticated']:
    st.warning("Please login from the main page")
    st.stop()

# Header
st.markdown("""
<div style="background: linear-gradient(135deg, #1B4B8C 0%, #2C5AA0 100%); padding: 1.5rem; border-radius: 10px; margin-bottom: 1.5rem;">
    <h1 style="color: white; margin: 0;">🏠 Executive Dashboard</h1>
    <p style="color: rgba(255,255,255,0.9); margin: 0.5rem 0 0 0;">Strategic overview for Tawuniya leadership</p>
</div>
""", unsafe_allow_html=True)

# Generate mock data
@st.cache_data(ttl=3600)
def load_executive_data():
    np.random.seed(42)
    n = 800
    
    regions = TawuniyaSettings.SAUDI_REGIONS
    
    df = pd.DataFrame({
        'policy_id': [f'POL-{i:06d}' for i in range(1, n + 1)],
        'region': np.random.choice(regions, n),
        'policy_type': np.random.choice(['Health', 'Motor', 'Property', 'Travel'], n, p=[0.4, 0.35, 0.15, 0.1]),
        'premium': np.random.uniform(2000, 25000, n).round(2),
        'claims': np.random.exponential(5000, n).round(2),
        'risk_category': np.random.choice(['High', 'Medium', 'Low'], n, p=[0.25, 0.45, 0.30]),
        'customer_segment': np.random.choice(['Individual', 'Corporate', 'SME'], n, p=[0.6, 0.25, 0.15]),
        'year': np.random.choice([2022, 2023, 2024, 2025], n),
        'quarter': np.random.choice(['Q1', 'Q2', 'Q3', 'Q4'], n)
    })
    
    df['profit'] = df['premium'] - df['claims']
    df['loss_ratio'] = (df['claims'] / df['premium']).clip(0, 2)
    
    return df

df = load_executive_data()

# Executive KPIs
st.markdown("### 📊 Executive KPIs")

col1, col2, col3, col4, col5, col6 = st.columns(6)

with col1:
    total_premium = df['premium'].sum()
    st.metric("Total Premium", f"SAR {total_premium/1e6:.1f}M", "+12.5%")

with col2:
    total_claims = df['claims'].sum()
    st.metric("Total Claims", f"SAR {total_claims/1e6:.1f}M", "-3.2%")

with col3:
    loss_ratio = (total_claims / total_premium) * 100
    st.metric("Loss Ratio", f"{loss_ratio:.1f}%", "-2.1%")

with col4:
    profit = total_premium - total_claims
    st.metric("Net Profit", f"SAR {profit/1e6:.1f}M", "+18.3%")

with col5:
    policies = len(df)
    st.metric("Active Policies", f"{policies:,}", "+156")

with col6:
    high_risk = (df['risk_category'] == 'High').mean() * 100
    st.metric("High Risk %", f"{high_risk:.1f}%", "-1.2%")

st.markdown("---")

# Charts Row 1
col1, col2 = st.columns(2)

with col1:
    st.markdown("### 📈 Premium by Region")
    regional = df.groupby('region')['premium'].sum().sort_values(ascending=True).tail(10)
    fig = px.bar(x=regional.values, y=regional.index, orientation='h',
                 color_discrete_sequence=['#1B4B8C'])
    fig.update_layout(height=400, xaxis_title="Premium (SAR)", yaxis_title="")
    st.plotly_chart(fig, use_container_width=True)

with col2:
    st.markdown("### 🎯 Portfolio Mix")
    portfolio = df.groupby('policy_type')['premium'].sum()
    fig = px.pie(values=portfolio.values, names=portfolio.index, hole=0.4,
                 color_discrete_sequence=['#1B4B8C', '#00A651', '#FF6B35', '#6C757D'])
    fig.update_layout(height=400)
    st.plotly_chart(fig, use_container_width=True)

# Charts Row 2
col1, col2 = st.columns(2)

with col1:
    st.markdown("### 📅 Quarterly Performance")
    quarterly = df.groupby(['year', 'quarter']).agg({
        'premium': 'sum',
        'claims': 'sum'
    }).reset_index()
    quarterly['period'] = quarterly['year'].astype(str) + ' ' + quarterly['quarter']
    
    fig = go.Figure()
    fig.add_trace(go.Bar(x=quarterly['period'], y=quarterly['premium'], name='Premium', marker_color='#1B4B8C'))
    fig.add_trace(go.Bar(x=quarterly['period'], y=quarterly['claims'], name='Claims', marker_color='#FF6B35'))
    fig.update_layout(height=400, barmode='group')
    st.plotly_chart(fig, use_container_width=True)

with col2:
    st.markdown("### ⚠️ Risk Distribution by Segment")
    risk_segment = df.groupby(['customer_segment', 'risk_category']).size().unstack(fill_value=0)
    fig = px.bar(risk_segment, barmode='stack',
                 color_discrete_map={'High': '#DC3545', 'Medium': '#FF6B35', 'Low': '#00A651'})
    fig.update_layout(height=400)
    st.plotly_chart(fig, use_container_width=True)

# Alerts Section
st.markdown("### 🚨 Executive Alerts")

alert_col1, alert_col2, alert_col3 = st.columns(3)

with alert_col1:
    st.error("""
    **⚠️ High Risk Alert**
    
    Eastern Region shows 15% increase in high-risk policies.
    Recommend underwriting review.
    """)

with alert_col2:
    st.warning("""
    **📊 Claims Spike**
    
    Motor claims up 8% in Q4.
    Fraud detection analysis recommended.
    """)

with alert_col3:
    st.success("""
    **✅ Target Achieved**
    
    Premium collection exceeded Q4 target by 12%.
    Riyadh region top performer.
    """)

# Footer
st.markdown("---")
st.markdown(f"*Last updated: {datetime.now().strftime('%Y-%m-%d %H:%M')} | Data Mode: Mock*")
