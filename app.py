"""
🏢 Decision Intelligence Lab - Tawuniya Insurance
Main Application Entry Point

Advanced Insurance Analytics Platform for Tawuniya Insurance Company
Providing real-time insights for intelligent insurance decisions.

Author: Decision Intelligence Lab Team
Version: 1.0.0
"""

import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
from datetime import datetime, timedelta
import hashlib
import os
import sys

# Add project root to path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from config.tawuniya_settings import TawuniyaSettings
# from config.chart_themes import ChartThemes  # Not used in main app

# =============================================================================
# PAGE CONFIGURATION
# =============================================================================
st.set_page_config(
    page_title="Decision Intelligence Lab | Tawuniya",
    page_icon="🏢",
    layout="wide",
    initial_sidebar_state="expanded",
    menu_items={
        'Get Help': 'https://tawuniya.com.sa/support',
        'Report a bug': 'mailto:support@tawuniya.com.sa',
        'About': """
        ## 🏢 Decision Intelligence Lab
        **Tawuniya Insurance Analytics Platform**
        
        Version 1.0.0 | © 2026 Tawuniya Insurance
        
        Advanced analytics for intelligent insurance decisions.
        """
    }
)

# =============================================================================
# CUSTOM CSS - TAWUNIYA BRANDING
# =============================================================================
def load_custom_css():
    """Load Tawuniya-branded custom CSS"""
    st.markdown("""
    <style>
    /* Tawuniya Corporate Colors */
    :root {
        --tawuniya-blue: #1B4B8C;
        --tawuniya-green: #00A651;
        --tawuniya-orange: #FF6B35;
        --tawuniya-dark: #2C3E50;
        --tawuniya-light: #F8F9FA;
    }
    
    /* Main Header Styling */
    .main-header {
        background: linear-gradient(135deg, #1B4B8C 0%, #2C5AA0 100%);
        padding: 1.5rem 2rem;
        border-radius: 10px;
        margin-bottom: 1.5rem;
        color: white;
        box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
    }
    
    .main-header h1 {
        color: white !important;
        margin: 0;
        font-size: 2rem;
    }
    
    .main-header p {
        color: rgba(255, 255, 255, 0.9);
        margin: 0.5rem 0 0 0;
    }
    
    /* KPI Card Styling */
    .kpi-card {
        background: white;
        padding: 1.2rem;
        border-radius: 10px;
        box-shadow: 0 2px 4px rgba(0, 0, 0, 0.08);
        border-left: 4px solid #1B4B8C;
        transition: transform 0.2s, box-shadow 0.2s;
    }
    
    .kpi-card:hover {
        transform: translateY(-2px);
        box-shadow: 0 4px 8px rgba(0, 0, 0, 0.12);
    }
    
    .kpi-value {
        font-size: 1.8rem;
        font-weight: 700;
        color: #1B4B8C;
        margin: 0;
    }
    
    .kpi-label {
        font-size: 0.85rem;
        color: #6c757d;
        margin: 0;
        text-transform: uppercase;
        letter-spacing: 0.5px;
    }
    
    .kpi-delta-positive {
        color: #00A651;
        font-size: 0.8rem;
    }
    
    .kpi-delta-negative {
        color: #FF6B35;
        font-size: 0.8rem;
    }
    
    /* Sidebar Styling */
    [data-testid="stSidebar"] {
        background: linear-gradient(180deg, #1B4B8C 0%, #0D2E5C 100%);
    }
    
    [data-testid="stSidebar"] .stMarkdown {
        color: white;
    }
    
    [data-testid="stSidebar"] label {
        color: white !important;
    }
    
    /* Section Headers */
    .section-header {
        color: #1B4B8C;
        font-size: 1.3rem;
        font-weight: 600;
        margin: 1.5rem 0 1rem 0;
        padding-bottom: 0.5rem;
        border-bottom: 2px solid #1B4B8C;
    }
    
    /* Alert Boxes */
    .alert-high {
        background: #FFE5E5;
        border-left: 4px solid #DC3545;
        padding: 1rem;
        border-radius: 5px;
        margin: 0.5rem 0;
    }
    
    .alert-medium {
        background: #FFF3E0;
        border-left: 4px solid #FF6B35;
        padding: 1rem;
        border-radius: 5px;
        margin: 0.5rem 0;
    }
    
    .alert-low {
        background: #E8F5E9;
        border-left: 4px solid #00A651;
        padding: 1rem;
        border-radius: 5px;
        margin: 0.5rem 0;
    }
    
    /* Data Tables */
    .dataframe {
        font-size: 0.85rem;
    }
    
    /* Footer */
    .footer {
        text-align: center;
        padding: 1rem;
        color: #6c757d;
        font-size: 0.8rem;
        border-top: 1px solid #dee2e6;
        margin-top: 2rem;
    }
    
    /* Hide Streamlit branding */
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    
    /* Metric styling */
    [data-testid="stMetricValue"] {
        color: #1B4B8C;
        font-weight: 700;
    }
    
    /* Button styling */
    .stButton > button {
        background: #1B4B8C;
        color: white;
        border: none;
        border-radius: 5px;
        padding: 0.5rem 1rem;
        transition: background 0.2s;
    }
    
    .stButton > button:hover {
        background: #0D2E5C;
    }
    </style>
    """, unsafe_allow_html=True)

# =============================================================================
# AUTHENTICATION SYSTEM
# =============================================================================
def hash_password(password: str) -> str:
    """Hash password using SHA-256"""
    return hashlib.sha256(password.encode()).hexdigest()

# User database
USERS = {
    'admin': {
        'password': hash_password('tawuniya2025'),
        'name': 'Administrator',
        'role': 'admin',
        'department': 'IT'
    },
    'executive': {
        'password': hash_password('executive2025'),
        'name': 'Executive User',
        'role': 'executive',
        'department': 'Management'
    },
    'analyst': {
        'password': hash_password('analyst2025'),
        'name': 'Data Analyst',
        'role': 'analyst',
        'department': 'Analytics'
    },
    'underwriter': {
        'password': hash_password('underwriter2025'),
        'name': 'Underwriter',
        'role': 'underwriter',
        'department': 'Underwriting'
    },
    'viewer': {
        'password': hash_password('viewer2025'),
        'name': 'Viewer',
        'role': 'viewer',
        'department': 'General'
    }
}

def authenticate(username: str, password: str) -> bool:
    """Authenticate user credentials"""
    if username in USERS:
        return USERS[username]['password'] == hash_password(password)
    return False

def login_page():
    """Display login page"""
    st.markdown("""
    <div style="text-align: center; padding: 2rem;">
        <h1 style="color: #1B4B8C;">🏢 Decision Intelligence Lab</h1>
        <h3 style="color: #6c757d;">Tawuniya Insurance Analytics Platform</h3>
    </div>
    """, unsafe_allow_html=True)
    
    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        st.markdown("### 🔐 Login")
        
        username = st.text_input("Username", key="login_username")
        password = st.text_input("Password", type="password", key="login_password")
        
        if st.button("Login", use_container_width=True):
            if authenticate(username, password):
                st.session_state['authenticated'] = True
                st.session_state['username'] = username
                st.session_state['user_info'] = USERS[username]
                st.success(f"Welcome, {USERS[username]['name']}!")
                st.rerun()
            else:
                st.error("Invalid username or password")
        
        st.markdown("---")
        st.markdown("""
        **Demo Credentials:**
        - admin / tawuniya2025
        - analyst / analyst2025
        - viewer / viewer2025
        """)

def logout():
    """Logout user"""
    for key in ['authenticated', 'username', 'user_info']:
        if key in st.session_state:
            del st.session_state[key]
    st.rerun()

# =============================================================================
# DATA GENERATION (MOCK DATA)
# =============================================================================
@st.cache_data(ttl=3600)
def generate_insurance_data(n_records: int = 800) -> pd.DataFrame:
    """Generate synthetic insurance policy data"""
    np.random.seed(42)
    
    regions = TawuniyaSettings.SAUDI_REGIONS
    policy_types = TawuniyaSettings.POLICY_TYPES
    risk_categories = list(TawuniyaSettings.RISK_CATEGORIES.keys())
    
    data = {
        'policy_id': [f'POL-{i:06d}' for i in range(1, n_records + 1)],
        'customer_id': [f'CUS-{np.random.randint(10000, 99999)}' for _ in range(n_records)],
        'policy_type': np.random.choice(policy_types, n_records, p=[0.4, 0.35, 0.15, 0.1]),
        'region': np.random.choice(regions, n_records),
        'premium_amount': np.random.uniform(2000, 25000, n_records).round(2),
        'risk_category': np.random.choice(risk_categories, n_records, p=[0.25, 0.45, 0.30]),
        'customer_age': np.random.randint(18, 75, n_records),
        'gender': np.random.choice(['Male', 'Female'], n_records, p=[0.55, 0.45]),
        'issue_date': pd.date_range(start='2020-01-01', periods=n_records, freq='D')[:n_records],
        'claims_count': np.random.poisson(1.5, n_records),
        'total_claims_amount': np.random.exponential(5000, n_records).round(2),
        'customer_satisfaction': np.random.uniform(3.0, 5.0, n_records).round(1)
    }
    
    df = pd.DataFrame(data)
    
    # Add derived columns
    df['claims_ratio'] = (df['total_claims_amount'] / df['premium_amount']).clip(0, 3).round(3)
    df['is_profitable'] = df['claims_ratio'] < 0.8
    df['year'] = df['issue_date'].dt.year
    
    return df

@st.cache_data(ttl=3600)
def generate_claims_data(n_records: int = 800) -> pd.DataFrame:
    """Generate synthetic claims data"""
    np.random.seed(43)
    
    regions = TawuniyaSettings.SAUDI_REGIONS
    claim_types = ['Medical', 'Accident', 'Property Damage', 'Theft', 'Natural Disaster', 'Other']
    statuses = ['Approved', 'Pending', 'Rejected', 'Under Review']
    
    data = {
        'claim_id': [f'CLM-{i:06d}' for i in range(1, n_records + 1)],
        'policy_id': [f'POL-{np.random.randint(1, 800):06d}' for _ in range(n_records)],
        'claim_amount': np.random.exponential(8000, n_records).round(2),
        'claim_type': np.random.choice(claim_types, n_records, p=[0.35, 0.25, 0.15, 0.1, 0.05, 0.1]),
        'claim_date': pd.date_range(start='2020-01-01', periods=n_records, freq='D')[:n_records],
        'status': np.random.choice(statuses, n_records, p=[0.5, 0.25, 0.15, 0.1]),
        'region': np.random.choice(regions, n_records),
        'processing_days': np.random.randint(1, 45, n_records),
        'fraud_flag': np.random.choice([True, False], n_records, p=[0.03, 0.97])
    }
    
    return pd.DataFrame(data)

@st.cache_data(ttl=3600)
def generate_health_metrics(n_records: int = 800) -> pd.DataFrame:
    """Generate synthetic health metrics data"""
    np.random.seed(44)
    
    regions = TawuniyaSettings.SAUDI_REGIONS
    
    data = {
        'record_id': range(1, n_records + 1),
        'customer_id': [f'CUS-{np.random.randint(10000, 99999)}' for _ in range(n_records)],
        'bmi': np.random.normal(26, 5, n_records).clip(16, 45).round(1),
        'health_score': np.random.randint(40, 100, n_records),
        'hospital_visits': np.random.poisson(2, n_records),
        'chronic_conditions': np.random.poisson(0.5, n_records),
        'region': np.random.choice(regions, n_records),
        'age': np.random.randint(18, 75, n_records),
        'smoker': np.random.choice([True, False], n_records, p=[0.15, 0.85]),
        'exercise_frequency': np.random.choice(['Never', 'Rarely', 'Sometimes', 'Often', 'Daily'], n_records)
    }
    
    df = pd.DataFrame(data)
    df['risk_level'] = pd.cut(df['health_score'], bins=[0, 50, 70, 100], labels=['High', 'Medium', 'Low'])
    
    return df

# =============================================================================
# DASHBOARD COMPONENTS
# =============================================================================
def render_header():
    """Render Tawuniya-branded header"""
    st.markdown("""
    <div class="main-header">
        <h1>🏢 Decision Intelligence Lab</h1>
        <p>Tawuniya Insurance Analytics Platform | Real-time insights for intelligent decisions</p>
    </div>
    """, unsafe_allow_html=True)

def render_kpi_cards(df: pd.DataFrame):
    """Render KPI cards with insurance metrics"""
    col1, col2, col3, col4, col5 = st.columns(5)
    
    total_policies = len(df)
    high_risk_pct = (df['risk_category'] == 'High').mean() * 100
    avg_premium = df['premium_amount'].mean()
    claims_ratio = df['claims_ratio'].mean() * 100
    avg_satisfaction = df['customer_satisfaction'].mean()
    
    with col1:
        st.metric(
            label="Total Policies",
            value=f"{total_policies:,}",
            delta=f"{total_policies/10:.0f}% of target"
        )
    
    with col2:
        st.metric(
            label="High Risk %",
            value=f"{high_risk_pct:.1f}%",
            delta=f"+{high_risk_pct - 30:.1f}%" if high_risk_pct > 30 else f"{high_risk_pct - 30:.1f}%",
            delta_color="inverse"
        )
    
    with col3:
        st.metric(
            label="Avg Premium (SAR)",
            value=f"{avg_premium:,.0f}",
            delta="-SAR 450"
        )
    
    with col4:
        st.metric(
            label="Claims Ratio",
            value=f"{claims_ratio:.1f}%",
            delta="+0.3%",
            delta_color="inverse"
        )
    
    with col5:
        st.metric(
            label="Satisfaction",
            value=f"{avg_satisfaction:.1f}/5.0",
            delta="+0.2"
        )

def render_sidebar():
    """Render sidebar with filters and user info"""
    with st.sidebar:
        # User info
        if 'user_info' in st.session_state:
            user = st.session_state['user_info']
            st.markdown(f"""
            <div style="background: rgba(255,255,255,0.1); padding: 1rem; border-radius: 10px; margin-bottom: 1rem;">
                <p style="color: white; margin: 0;"><strong>👤 {user['name']}</strong></p>
                <p style="color: rgba(255,255,255,0.7); margin: 0; font-size: 0.8rem;">Role: {user['role'].title()}</p>
                <p style="color: rgba(255,255,255,0.7); margin: 0; font-size: 0.8rem;">Dept: {user['department']}</p>
            </div>
            """, unsafe_allow_html=True)
            
            if st.button("🚪 Logout", use_container_width=True):
                logout()
        
        st.markdown("---")
        st.markdown("### 🔍 Filters")
        
        # Region filter
        regions = ['All'] + TawuniyaSettings.SAUDI_REGIONS
        selected_region = st.selectbox("Region", regions)
        
        # Policy type filter
        policy_types = ['All'] + TawuniyaSettings.POLICY_TYPES
        selected_policy = st.selectbox("Policy Type", policy_types)
        
        # Risk category filter
        risk_cats = ['All'] + list(TawuniyaSettings.RISK_CATEGORIES.keys())
        selected_risk = st.selectbox("Risk Category", risk_cats)
        
        # Age range filter
        age_range = st.slider("Customer Age", 18, 75, (18, 75))
        
        st.markdown("---")
        st.markdown("### 📊 Quick Stats")
        st.markdown(f"**Last Updated:** {datetime.now().strftime('%Y-%m-%d %H:%M')}")
        st.markdown(f"**Data Mode:** Mock Data")
        
        return {
            'region': selected_region,
            'policy_type': selected_policy,
            'risk_category': selected_risk,
            'age_range': age_range
        }

def apply_filters(df: pd.DataFrame, filters: dict) -> pd.DataFrame:
    """Apply sidebar filters to dataframe"""
    filtered_df = df.copy()
    
    if filters['region'] != 'All':
        filtered_df = filtered_df[filtered_df['region'] == filters['region']]
    
    if filters['policy_type'] != 'All':
        filtered_df = filtered_df[filtered_df['policy_type'] == filters['policy_type']]
    
    if filters['risk_category'] != 'All':
        filtered_df = filtered_df[filtered_df['risk_category'] == filters['risk_category']]
    
    filtered_df = filtered_df[
        (filtered_df['customer_age'] >= filters['age_range'][0]) &
        (filtered_df['customer_age'] <= filters['age_range'][1])
    ]
    
    return filtered_df

# =============================================================================
# VISUALIZATION FUNCTIONS
# =============================================================================
def create_risk_distribution_chart(df: pd.DataFrame) -> go.Figure:
    """Create risk distribution pie chart"""
    risk_counts = df['risk_category'].value_counts()
    
    colors = {
        'High': '#DC3545',
        'Medium': '#FF6B35',
        'Low': '#00A651'
    }
    
    fig = go.Figure(data=[go.Pie(
        labels=risk_counts.index,
        values=risk_counts.values,
        hole=0.4,
        marker_colors=[colors.get(cat, '#1B4B8C') for cat in risk_counts.index],
        textinfo='percent+label',
        textposition='outside'
    )])
    
    fig.update_layout(
        title="Risk Distribution",
        showlegend=True,
        height=350,
        margin=dict(t=50, b=20, l=20, r=20)
    )
    
    return fig

def create_regional_chart(df: pd.DataFrame) -> go.Figure:
    """Create regional performance bar chart"""
    regional_data = df.groupby('region').agg({
        'premium_amount': 'sum',
        'total_claims_amount': 'sum',
        'policy_id': 'count'
    }).reset_index()
    
    regional_data.columns = ['Region', 'Total Premium', 'Total Claims', 'Policy Count']
    regional_data = regional_data.sort_values('Total Premium', ascending=True).tail(10)
    
    fig = go.Figure()
    
    fig.add_trace(go.Bar(
        y=regional_data['Region'],
        x=regional_data['Total Premium'],
        name='Premium',
        orientation='h',
        marker_color='#1B4B8C'
    ))
    
    fig.add_trace(go.Bar(
        y=regional_data['Region'],
        x=regional_data['Total Claims'],
        name='Claims',
        orientation='h',
        marker_color='#FF6B35'
    ))
    
    fig.update_layout(
        title="Top 10 Regions by Premium",
        barmode='group',
        height=400,
        xaxis_title="Amount (SAR)",
        yaxis_title="",
        legend=dict(orientation='h', yanchor='bottom', y=1.02, xanchor='right', x=1)
    )
    
    return fig

def create_policy_type_chart(df: pd.DataFrame) -> go.Figure:
    """Create policy type distribution chart"""
    policy_counts = df['policy_type'].value_counts()
    
    fig = go.Figure(data=[go.Bar(
        x=policy_counts.index,
        y=policy_counts.values,
        marker_color=['#1B4B8C', '#00A651', '#FF6B35', '#6C757D'][:len(policy_counts)]
    )])
    
    fig.update_layout(
        title="Policy Type Distribution",
        xaxis_title="Policy Type",
        yaxis_title="Count",
        height=350
    )
    
    return fig

def create_claims_trend_chart(df: pd.DataFrame) -> go.Figure:
    """Create claims trend line chart"""
    # Group by month
    df['month'] = df['issue_date'].dt.to_period('M').astype(str)
    monthly_data = df.groupby('month').agg({
        'total_claims_amount': 'sum',
        'premium_amount': 'sum'
    }).reset_index()
    
    fig = go.Figure()
    
    fig.add_trace(go.Scatter(
        x=monthly_data['month'],
        y=monthly_data['premium_amount'],
        name='Premium',
        line=dict(color='#1B4B8C', width=2),
        mode='lines+markers'
    ))
    
    fig.add_trace(go.Scatter(
        x=monthly_data['month'],
        y=monthly_data['total_claims_amount'],
        name='Claims',
        line=dict(color='#FF6B35', width=2),
        mode='lines+markers'
    ))
    
    fig.update_layout(
        title="Premium vs Claims Trend",
        xaxis_title="Month",
        yaxis_title="Amount (SAR)",
        height=350,
        legend=dict(orientation='h', yanchor='bottom', y=1.02, xanchor='right', x=1)
    )
    
    return fig

# =============================================================================
# MAIN APPLICATION
# =============================================================================
def main():
    """Main application entry point"""
    # Load custom CSS
    load_custom_css()
    
    # Check authentication
    if 'authenticated' not in st.session_state or not st.session_state['authenticated']:
        login_page()
        return
    
    # Render sidebar and get filters
    filters = render_sidebar()
    
    # Render header
    render_header()
    
    # Load data
    df_policies = generate_insurance_data()
    df_claims = generate_claims_data()
    df_health = generate_health_metrics()
    
    # Apply filters
    filtered_df = apply_filters(df_policies, filters)
    
    # Show filter status
    st.markdown(f"**Showing {len(filtered_df):,} of {len(df_policies):,} policies**")
    
    # KPI Cards
    st.markdown('<p class="section-header">📊 Key Performance Indicators</p>', unsafe_allow_html=True)
    render_kpi_cards(filtered_df)
    
    st.markdown("---")
    
    # Charts Row 1
    st.markdown('<p class="section-header">📈 Distribution Analysis</p>', unsafe_allow_html=True)
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.plotly_chart(create_risk_distribution_chart(filtered_df), use_container_width=True)
    
    with col2:
        st.plotly_chart(create_policy_type_chart(filtered_df), use_container_width=True)
    
    with col3:
        # Gender distribution
        gender_counts = filtered_df['gender'].value_counts()
        fig = go.Figure(data=[go.Pie(
            labels=gender_counts.index,
            values=gender_counts.values,
            hole=0.4,
            marker_colors=['#1B4B8C', '#00A651']
        )])
        fig.update_layout(title="Gender Distribution", height=350)
        st.plotly_chart(fig, use_container_width=True)
    
    st.markdown("---")
    
    # Charts Row 2
    st.markdown('<p class="section-header">🌍 Regional Performance</p>', unsafe_allow_html=True)
    col1, col2 = st.columns(2)
    
    with col1:
        st.plotly_chart(create_regional_chart(filtered_df), use_container_width=True)
    
    with col2:
        st.plotly_chart(create_claims_trend_chart(filtered_df), use_container_width=True)
    
    st.markdown("---")
    
    # Data Table
    st.markdown('<p class="section-header">📋 Recent Policies</p>', unsafe_allow_html=True)
    
    display_cols = ['policy_id', 'customer_id', 'policy_type', 'region', 'premium_amount', 
                    'risk_category', 'customer_age', 'claims_ratio']
    st.dataframe(
        filtered_df[display_cols].head(20),
        use_container_width=True,
        hide_index=True
    )
    
    # Export button
    col1, col2, col3 = st.columns([1, 1, 2])
    with col1:
        csv = filtered_df.to_csv(index=False)
        st.download_button(
            label="📥 Export to CSV",
            data=csv,
            file_name=f"tawuniya_policies_{datetime.now().strftime('%Y%m%d')}.csv",
            mime="text/csv"
        )
    
    # Footer
    st.markdown("""
    <div class="footer">
        <p>🏢 Decision Intelligence Lab | Tawuniya Insurance © 2026</p>
        <p>Advanced Analytics for Intelligent Insurance Decisions</p>
    </div>
    """, unsafe_allow_html=True)

if __name__ == "__main__":
    main()
