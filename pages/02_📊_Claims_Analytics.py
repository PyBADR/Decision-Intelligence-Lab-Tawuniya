"""
📊 Claims Analytics - Tawuniya Decision Intelligence Lab
Comprehensive claims analysis and processing efficiency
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

st.set_page_config(page_title="Claims Analytics | Tawuniya", page_icon="📊", layout="wide")

if 'authenticated' not in st.session_state or not st.session_state['authenticated']:
    st.warning("Please login from the main page")
    st.stop()

st.markdown("""
<div style="background: linear-gradient(135deg, #1B4B8C 0%, #2C5AA0 100%); padding: 1.5rem; border-radius: 10px; margin-bottom: 1.5rem;">
    <h1 style="color: white; margin: 0;">📊 Claims Analytics</h1>
    <p style="color: rgba(255,255,255,0.9); margin: 0.5rem 0 0 0;">Comprehensive claims analysis and processing efficiency</p>
</div>
""", unsafe_allow_html=True)

@st.cache_data(ttl=3600)
def load_claims_data():
    np.random.seed(43)
    n = 800
    regions = TawuniyaSettings.SAUDI_REGIONS
    claim_types = ['Medical', 'Accident', 'Property Damage', 'Theft', 'Natural Disaster', 'Other']
    statuses = ['Approved', 'Pending', 'Rejected', 'Under Review']
    
    df = pd.DataFrame({
        'claim_id': [f'CLM-{i:06d}' for i in range(1, n + 1)],
        'policy_id': [f'POL-{np.random.randint(1, 800):06d}' for _ in range(n)],
        'claim_amount': np.random.exponential(8000, n).round(2),
        'claim_type': np.random.choice(claim_types, n, p=[0.35, 0.25, 0.15, 0.1, 0.05, 0.1]),
        'claim_date': pd.date_range(start='2023-01-01', periods=n, freq='D')[:n],
        'status': np.random.choice(statuses, n, p=[0.5, 0.25, 0.15, 0.1]),
        'region': np.random.choice(regions, n),
        'processing_days': np.random.randint(1, 45, n),
        'fraud_flag': np.random.choice([True, False], n, p=[0.03, 0.97]),
        'adjuster': np.random.choice(['Ahmed', 'Mohammed', 'Sara', 'Fatima', 'Omar'], n)
    })
    df['month'] = df['claim_date'].dt.to_period('M').astype(str)
    return df

df = load_claims_data()

# Sidebar filters
with st.sidebar:
    st.markdown("### 🔍 Filters")
    selected_status = st.multiselect("Status", df['status'].unique(), default=df['status'].unique())
    selected_type = st.multiselect("Claim Type", df['claim_type'].unique(), default=df['claim_type'].unique())
    date_range = st.date_input("Date Range", [df['claim_date'].min(), df['claim_date'].max()])

filtered_df = df[
    (df['status'].isin(selected_status)) &
    (df['claim_type'].isin(selected_type))
]

# KPIs
st.markdown("### 📊 Claims KPIs")
col1, col2, col3, col4, col5 = st.columns(5)

with col1:
    st.metric("Total Claims", f"{len(filtered_df):,}", "+45")
with col2:
    st.metric("Total Amount", f"SAR {filtered_df['claim_amount'].sum()/1e6:.2f}M", "+8.2%")
with col3:
    approval_rate = (filtered_df['status'] == 'Approved').mean() * 100
    st.metric("Approval Rate", f"{approval_rate:.1f}%", "+2.3%")
with col4:
    avg_processing = filtered_df['processing_days'].mean()
    st.metric("Avg Processing Days", f"{avg_processing:.1f}", "-3 days")
with col5:
    fraud_rate = filtered_df['fraud_flag'].mean() * 100
    st.metric("Fraud Flag Rate", f"{fraud_rate:.1f}%", "-0.5%")

st.markdown("---")

# Charts
col1, col2 = st.columns(2)

with col1:
    st.markdown("### 📈 Claims by Type")
    type_data = filtered_df.groupby('claim_type')['claim_amount'].sum().sort_values(ascending=True)
    fig = px.bar(x=type_data.values, y=type_data.index, orientation='h',
                 color_discrete_sequence=['#1B4B8C'])
    fig.update_layout(height=350, xaxis_title="Amount (SAR)", yaxis_title="")
    st.plotly_chart(fig, use_container_width=True)

with col2:
    st.markdown("### 📊 Status Distribution")
    status_data = filtered_df['status'].value_counts()
    colors = {'Approved': '#00A651', 'Pending': '#FF6B35', 'Rejected': '#DC3545', 'Under Review': '#1B4B8C'}
    fig = px.pie(values=status_data.values, names=status_data.index, hole=0.4,
                 color=status_data.index, color_discrete_map=colors)
    fig.update_layout(height=350)
    st.plotly_chart(fig, use_container_width=True)

col1, col2 = st.columns(2)

with col1:
    st.markdown("### 📅 Monthly Claims Trend")
    monthly = filtered_df.groupby('month').agg({'claim_amount': 'sum', 'claim_id': 'count'}).reset_index()
    fig = go.Figure()
    fig.add_trace(go.Scatter(x=monthly['month'], y=monthly['claim_amount'], name='Amount', line=dict(color='#1B4B8C')))
    fig.update_layout(height=350)
    st.plotly_chart(fig, use_container_width=True)

with col2:
    st.markdown("### ⏱️ Processing Time Distribution")
    fig = px.histogram(filtered_df, x='processing_days', nbins=20, color_discrete_sequence=['#1B4B8C'])
    fig.update_layout(height=350, xaxis_title="Days", yaxis_title="Count")
    st.plotly_chart(fig, use_container_width=True)

# Regional Analysis
st.markdown("### 🌍 Regional Claims Analysis")
regional = filtered_df.groupby('region').agg({
    'claim_amount': ['sum', 'mean', 'count'],
    'processing_days': 'mean'
}).round(2)
regional.columns = ['Total Amount', 'Avg Amount', 'Count', 'Avg Processing Days']
regional = regional.sort_values('Total Amount', ascending=False)
st.dataframe(regional, use_container_width=True)

# Fraud Detection
st.markdown("### 🚨 Fraud Detection Alerts")
fraud_claims = filtered_df[filtered_df['fraud_flag'] == True]
if len(fraud_claims) > 0:
    st.warning(f"**{len(fraud_claims)} claims flagged for potential fraud review**")
    st.dataframe(fraud_claims[['claim_id', 'claim_amount', 'claim_type', 'region', 'status']].head(10), use_container_width=True)
else:
    st.success("No fraud flags detected in current selection")

# Export
st.markdown("---")
col1, col2, col3 = st.columns([1, 1, 2])
with col1:
    csv = filtered_df.to_csv(index=False)
    st.download_button("📥 Export Claims Data", csv, f"claims_{datetime.now().strftime('%Y%m%d')}.csv", "text/csv")
