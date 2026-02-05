"""
💰 Financial Analysis - Tawuniya Decision Intelligence Lab
Cost and premium analysis for financial insights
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

st.set_page_config(page_title="Financial Analysis | Tawuniya", page_icon="💰", layout="wide")

if 'authenticated' not in st.session_state or not st.session_state['authenticated']:
    st.warning("Please login from the main page")
    st.stop()

st.markdown("""
<div style="background: linear-gradient(135deg, #1B4B8C 0%, #2C5AA0 100%); padding: 1.5rem; border-radius: 10px; margin-bottom: 1.5rem;">
    <h1 style="color: white; margin: 0;">💰 Financial Analysis</h1>
    <p style="color: rgba(255,255,255,0.9); margin: 0.5rem 0 0 0;">Premium, claims, and profitability analysis</p>
</div>
""", unsafe_allow_html=True)

@st.cache_data(ttl=3600)
def load_financial_data():
    np.random.seed(45)
    n = 800
    regions = TawuniyaSettings.SAUDI_REGIONS
    
    df = pd.DataFrame({
        'policy_id': [f'POL-{i:06d}' for i in range(1, n + 1)],
        'region': np.random.choice(regions, n),
        'policy_type': np.random.choice(['Health', 'Motor', 'Property', 'Travel'], n, p=[0.4, 0.35, 0.15, 0.1]),
        'premium': np.random.uniform(2000, 25000, n).round(2),
        'claims_paid': np.random.exponential(5000, n).round(2),
        'operating_cost': np.random.uniform(200, 2000, n).round(2),
        'year': np.random.choice([2022, 2023, 2024, 2025], n),
        'quarter': np.random.choice(['Q1', 'Q2', 'Q3', 'Q4'], n),
        'channel': np.random.choice(['Direct', 'Agent', 'Online', 'Corporate'], n)
    })
    
    df['profit'] = df['premium'] - df['claims_paid'] - df['operating_cost']
    df['loss_ratio'] = (df['claims_paid'] / df['premium']).clip(0, 2).round(3)
    df['expense_ratio'] = (df['operating_cost'] / df['premium']).round(3)
    df['combined_ratio'] = df['loss_ratio'] + df['expense_ratio']
    df['is_profitable'] = df['profit'] > 0
    
    return df

df = load_financial_data()

# Financial KPIs
st.markdown("### 📊 Financial KPIs")
col1, col2, col3, col4, col5, col6 = st.columns(6)

total_premium = df['premium'].sum()
total_claims = df['claims_paid'].sum()
total_profit = df['profit'].sum()

with col1:
    st.metric("Total Premium", f"SAR {total_premium/1e6:.2f}M", "+15.3%")
with col2:
    st.metric("Total Claims", f"SAR {total_claims/1e6:.2f}M", "-2.1%")
with col3:
    st.metric("Net Profit", f"SAR {total_profit/1e6:.2f}M", "+22.5%")
with col4:
    loss_ratio = (total_claims / total_premium) * 100
    st.metric("Loss Ratio", f"{loss_ratio:.1f}%", "-3.2%")
with col5:
    profit_margin = (total_profit / total_premium) * 100
    st.metric("Profit Margin", f"{profit_margin:.1f}%", "+4.1%")
with col6:
    profitable_pct = df['is_profitable'].mean() * 100
    st.metric("Profitable Policies", f"{profitable_pct:.1f}%", "+2.8%")

st.markdown("---")

# Charts Row 1
col1, col2 = st.columns(2)

with col1:
    st.markdown("### 📈 Premium vs Claims by Product")
    product_data = df.groupby('policy_type').agg({'premium': 'sum', 'claims_paid': 'sum'}).reset_index()
    fig = go.Figure()
    fig.add_trace(go.Bar(x=product_data['policy_type'], y=product_data['premium'], name='Premium', marker_color='#1B4B8C'))
    fig.add_trace(go.Bar(x=product_data['policy_type'], y=product_data['claims_paid'], name='Claims', marker_color='#FF6B35'))
    fig.update_layout(height=400, barmode='group')
    st.plotly_chart(fig, use_container_width=True)

with col2:
    st.markdown("### 💵 Profit by Channel")
    channel_profit = df.groupby('channel')['profit'].sum().sort_values(ascending=True)
    colors = ['#DC3545' if x < 0 else '#00A651' for x in channel_profit.values]
    fig = px.bar(x=channel_profit.values, y=channel_profit.index, orientation='h', color_discrete_sequence=['#1B4B8C'])
    fig.update_traces(marker_color=colors)
    fig.update_layout(height=400, xaxis_title="Profit (SAR)", yaxis_title="")
    st.plotly_chart(fig, use_container_width=True)

# Charts Row 2
col1, col2 = st.columns(2)

with col1:
    st.markdown("### 📅 Quarterly Financial Trend")
    quarterly = df.groupby(['year', 'quarter']).agg({'premium': 'sum', 'claims_paid': 'sum', 'profit': 'sum'}).reset_index()
    quarterly['period'] = quarterly['year'].astype(str) + ' ' + quarterly['quarter']
    fig = go.Figure()
    fig.add_trace(go.Scatter(x=quarterly['period'], y=quarterly['premium'], name='Premium', line=dict(color='#1B4B8C')))
    fig.add_trace(go.Scatter(x=quarterly['period'], y=quarterly['claims_paid'], name='Claims', line=dict(color='#FF6B35')))
    fig.add_trace(go.Scatter(x=quarterly['period'], y=quarterly['profit'], name='Profit', line=dict(color='#00A651')))
    fig.update_layout(height=400)
    st.plotly_chart(fig, use_container_width=True)

with col2:
    st.markdown("### 🎯 Combined Ratio Distribution")
    fig = px.histogram(df, x='combined_ratio', nbins=30, color_discrete_sequence=['#1B4B8C'])
    fig.add_vline(x=1.0, line_dash="dash", line_color="red", annotation_text="Break-even")
    fig.update_layout(height=400, xaxis_title="Combined Ratio", yaxis_title="Count")
    st.plotly_chart(fig, use_container_width=True)

# Regional Profitability
st.markdown("### 🌍 Regional Profitability")
regional = df.groupby('region').agg({
    'premium': 'sum',
    'claims_paid': 'sum',
    'profit': 'sum',
    'policy_id': 'count'
}).round(2).reset_index()
regional.columns = ['Region', 'Premium', 'Claims', 'Profit', 'Policies']
regional['Profit Margin %'] = ((regional['Profit'] / regional['Premium']) * 100).round(1)
regional = regional.sort_values('Profit', ascending=False)

st.dataframe(regional, use_container_width=True, hide_index=True)

# Export
st.markdown("---")
col1, col2, col3 = st.columns([1, 1, 2])
with col1:
    csv = df.to_csv(index=False)
    st.download_button("📥 Export Financial Data", csv, f"financial_{datetime.now().strftime('%Y%m%d')}.csv", "text/csv")
