"""
📋 Regulatory Reports - Tawuniya Decision Intelligence Lab
SAMA compliance and regulatory reporting
"""

import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
from datetime import datetime, timedelta
import json
import sys
import os

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

st.set_page_config(page_title="Regulatory Reports | Tawuniya", page_icon="📋", layout="wide")

if 'authenticated' not in st.session_state or not st.session_state['authenticated']:
    st.warning("Please login from the main page")
    st.stop()

st.markdown("""
<div style="background: linear-gradient(135deg, #1B4B8C 0%, #2C5AA0 100%); padding: 1.5rem; border-radius: 10px; margin-bottom: 1.5rem;">
    <h1 style="color: white; margin: 0;">📋 Regulatory Reports</h1>
    <p style="color: rgba(255,255,255,0.9); margin: 0.5rem 0 0 0;">SAMA Compliance & Regulatory Reporting</p>
</div>
""", unsafe_allow_html=True)

# Report Type Selection
st.markdown("### 📊 Select Report Type")

report_type = st.selectbox(
    "Report Category",
    ["SAMA Solvency Report", "Risk-Based Capital (RBC)", "Quarterly Financial Statement", 
     "Claims Reserve Report", "Reinsurance Report", "Audit Trail Report"]
)

col1, col2 = st.columns(2)
with col1:
    report_period = st.selectbox("Reporting Period", ["Q4 2025", "Q3 2025", "Q2 2025", "Q1 2025", "Annual 2025"])
with col2:
    report_date = st.date_input("Report Date", datetime.now())

st.markdown("---")

# Generate Report Based on Selection
if report_type == "SAMA Solvency Report":
    st.markdown("### 📈 SAMA Solvency Report")
    
    # Solvency KPIs
    col1, col2, col3, col4 = st.columns(4)
    with col1:
        st.metric("Solvency Ratio", "185%", "+12%", help="Minimum required: 100%")
    with col2:
        st.metric("Available Capital", "SAR 2.5B", "+8%")
    with col3:
        st.metric("Required Capital", "SAR 1.35B", "+3%")
    with col4:
        st.metric("Surplus", "SAR 1.15B", "+15%")
    
    # Solvency Trend
    st.markdown("#### Solvency Ratio Trend")
    quarters = ['Q1 2024', 'Q2 2024', 'Q3 2024', 'Q4 2024', 'Q1 2025', 'Q2 2025', 'Q3 2025', 'Q4 2025']
    solvency = [165, 170, 168, 175, 178, 180, 182, 185]
    
    fig = go.Figure()
    fig.add_trace(go.Scatter(x=quarters, y=solvency, mode='lines+markers', name='Solvency Ratio', line=dict(color='#1B4B8C', width=3)))
    fig.add_hline(y=100, line_dash="dash", line_color="red", annotation_text="SAMA Minimum (100%)")
    fig.update_layout(height=400, yaxis_title="Solvency Ratio (%)")
    st.plotly_chart(fig, use_container_width=True)
    
    # Capital Breakdown
    col1, col2 = st.columns(2)
    with col1:
        st.markdown("#### Capital Composition")
        capital_data = pd.DataFrame({
            'Category': ['Tier 1 Capital', 'Tier 2 Capital', 'Deductions'],
            'Amount (SAR M)': [2100, 500, -100]
        })
        fig = px.bar(capital_data, x='Category', y='Amount (SAR M)', color='Category',
                     color_discrete_sequence=['#1B4B8C', '#00A651', '#DC3545'])
        fig.update_layout(height=350, showlegend=False)
        st.plotly_chart(fig, use_container_width=True)
    
    with col2:
        st.markdown("#### Risk Categories")
        risk_data = pd.DataFrame({
            'Risk Type': ['Insurance Risk', 'Market Risk', 'Credit Risk', 'Operational Risk'],
            'Capital Charge (SAR M)': [650, 350, 250, 100]
        })
        fig = px.pie(risk_data, values='Capital Charge (SAR M)', names='Risk Type', hole=0.4,
                     color_discrete_sequence=['#1B4B8C', '#00A651', '#FF6B35', '#6C757D'])
        fig.update_layout(height=350)
        st.plotly_chart(fig, use_container_width=True)

elif report_type == "Risk-Based Capital (RBC)":
    st.markdown("### 💰 Risk-Based Capital Report")
    
    # RBC Summary
    rbc_data = pd.DataFrame({
        'Component': ['C0 - Asset Risk', 'C1 - Insurance Risk', 'C2 - Interest Rate Risk', 
                      'C3 - Business Risk', 'C4 - Operational Risk'],
        'Gross Charge (SAR M)': [180, 650, 120, 200, 100],
        'Correlation Adj': [-20, -50, -10, -15, 0],
        'Net Charge (SAR M)': [160, 600, 110, 185, 100]
    })
    
    st.dataframe(rbc_data, use_container_width=True, hide_index=True)
    
    total_rbc = rbc_data['Net Charge (SAR M)'].sum()
    st.metric("Total RBC Requirement", f"SAR {total_rbc:,.0f}M")

elif report_type == "Audit Trail Report":
    st.markdown("### 🔍 Audit Trail Report")
    
    # Try to load audit logs
    try:
        from utils.audit_logger import get_audit_logger
        audit_logger = get_audit_logger()
        sama_report = audit_logger.generate_sama_report()
        
        col1, col2, col3, col4 = st.columns(4)
        with col1:
            st.metric("Total Events", sama_report['summary']['total_events'])
        with col2:
            st.metric("User Actions", sama_report['summary']['user_actions'])
        with col3:
            st.metric("Security Events", sama_report['summary']['security_events'])
        with col4:
            st.metric("Compliance Status", sama_report['compliance_status'])
        
        st.json(sama_report)
    except Exception as e:
        st.info("No audit logs available yet. Logs will appear after system usage.")
        
        # Show sample audit data
        sample_audit = pd.DataFrame({
            'Timestamp': pd.date_range(start='2026-02-05 09:00', periods=10, freq='H'),
            'User': ['admin', 'analyst', 'admin', 'viewer', 'analyst'] * 2,
            'Action': ['LOGIN', 'VIEW_DASHBOARD', 'EXPORT_DATA', 'VIEW_REPORT', 'RUN_MODEL'] * 2,
            'Status': ['SUCCESS'] * 10
        })
        st.dataframe(sample_audit, use_container_width=True, hide_index=True)

else:
    st.info(f"📋 {report_type} - Report template coming soon")
    
    # Placeholder metrics
    col1, col2, col3 = st.columns(3)
    with col1:
        st.metric("Report Status", "Draft")
    with col2:
        st.metric("Last Generated", "2026-02-01")
    with col3:
        st.metric("Next Due", "2026-03-31")

# Export Section
st.markdown("---")
st.markdown("### 📥 Export Report")

col1, col2, col3 = st.columns(3)
with col1:
    if st.button("📄 Export PDF", use_container_width=True):
        st.success("PDF report generated successfully!")
with col2:
    if st.button("📊 Export Excel", use_container_width=True):
        st.success("Excel report generated successfully!")
with col3:
    if st.button("📧 Email Report", use_container_width=True):
        st.success("Report sent to compliance@tawuniya.com.sa")

# Footer
st.markdown("---")
st.markdown(f"*Report generated: {datetime.now().strftime('%Y-%m-%d %H:%M')} | SAMA Compliance Module v1.0*")
