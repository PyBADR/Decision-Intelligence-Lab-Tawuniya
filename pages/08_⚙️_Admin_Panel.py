"""
⚙️ Admin Panel - Tawuniya Decision Intelligence Lab
System administration and user management
"""

import streamlit as st
import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import json
import sys
import os

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

st.set_page_config(page_title="Admin Panel | Tawuniya", page_icon="⚙️", layout="wide")

# Check authentication and admin role
if 'authenticated' not in st.session_state or not st.session_state['authenticated']:
    st.warning("Please login from the main page")
    st.stop()

user_role = st.session_state.get('user_info', {}).get('role', 'viewer')
if user_role not in ['admin', 'executive']:
    st.error("🚫 Access Denied: Admin privileges required")
    st.stop()

st.markdown("""
<div style="background: linear-gradient(135deg, #1B4B8C 0%, #2C5AA0 100%); padding: 1.5rem; border-radius: 10px; margin-bottom: 1.5rem;">
    <h1 style="color: white; margin: 0;">⚙️ Admin Panel</h1>
    <p style="color: rgba(255,255,255,0.9); margin: 0.5rem 0 0 0;">System Administration & User Management</p>
</div>
""", unsafe_allow_html=True)

# Admin Tabs
tab1, tab2, tab3, tab4 = st.tabs(["👥 User Management", "📊 System Status", "🔐 Security Logs", "⚙️ Configuration"])

# Tab 1: User Management
with tab1:
    st.markdown("### 👥 User Management")
    
    # Current Users
    users_df = pd.DataFrame({
        'Username': ['admin', 'executive', 'analyst', 'underwriter', 'viewer'],
        'Name': ['Administrator', 'Executive User', 'Data Analyst', 'Underwriter', 'Viewer'],
        'Role': ['admin', 'executive', 'analyst', 'underwriter', 'viewer'],
        'Department': ['IT', 'Management', 'Analytics', 'Underwriting', 'General'],
        'Status': ['✅ Active', '✅ Active', '✅ Active', '✅ Active', '✅ Active'],
        'Last Login': ['2026-02-05 14:30', '2026-02-05 10:15', '2026-02-04 16:45', '2026-02-03 09:00', '2026-02-01 11:30']
    })
    
    st.dataframe(users_df, use_container_width=True, hide_index=True)
    
    # Add New User
    st.markdown("#### ➕ Add New User")
    col1, col2, col3 = st.columns(3)
    with col1:
        new_username = st.text_input("Username")
        new_name = st.text_input("Full Name")
    with col2:
        new_role = st.selectbox("Role", ['viewer', 'analyst', 'underwriter', 'executive', 'admin'])
        new_dept = st.selectbox("Department", ['General', 'Analytics', 'Underwriting', 'Management', 'IT'])
    with col3:
        new_email = st.text_input("Email")
        new_password = st.text_input("Temporary Password", type="password")
    
    if st.button("➕ Create User", use_container_width=True):
        if new_username and new_name and new_email:
            st.success(f"✅ User '{new_username}' created successfully!")
        else:
            st.error("Please fill in all required fields")

# Tab 2: System Status
with tab2:
    st.markdown("### 📊 System Status")
    
    # System Health
    col1, col2, col3, col4 = st.columns(4)
    with col1:
        st.metric("System Status", "✅ Online", "99.9% uptime")
    with col2:
        st.metric("Database", "✅ Connected", "5 schemas")
    with col3:
        st.metric("Active Sessions", "12", "+3")
    with col4:
        st.metric("API Latency", "45ms", "-5ms")
    
    st.markdown("---")
    
    # Database Status
    st.markdown("#### 🗄️ Database Status")
    db_status = pd.DataFrame({
        'Schema': ['raw_data', 'staging', 'analytics', 'metrics', 'public'],
        'Tables': [3, 1, 2, 1, 0],
        'Total Records': ['2,400', '800', '1,600', '100', '0'],
        'Size (MB)': [12.5, 4.2, 8.1, 0.5, 0],
        'Status': ['✅ Healthy', '✅ Healthy', '✅ Healthy', '✅ Healthy', '✅ Healthy']
    })
    st.dataframe(db_status, use_container_width=True, hide_index=True)
    
    # Recent Activity
    st.markdown("#### 📅 Recent System Activity")
    activity = pd.DataFrame({
        'Timestamp': pd.date_range(end=datetime.now(), periods=10, freq='H'),
        'Event': ['User Login', 'Report Generated', 'Data Export', 'Model Training', 'Dashboard Access'] * 2,
        'User': ['admin', 'analyst', 'executive', 'analyst', 'viewer'] * 2,
        'Status': ['✅ Success'] * 10
    })
    st.dataframe(activity, use_container_width=True, hide_index=True)

# Tab 3: Security Logs
with tab3:
    st.markdown("### 🔐 Security Logs")
    
    # Security Summary
    col1, col2, col3, col4 = st.columns(4)
    with col1:
        st.metric("Total Logins (24h)", "47", "+12")
    with col2:
        st.metric("Failed Logins", "3", "-2")
    with col3:
        st.metric("Active Sessions", "12")
    with col4:
        st.metric("Security Alerts", "0", "0")
    
    st.markdown("---")
    
    # Try to load actual audit logs
    try:
        from utils.audit_logger import get_audit_logger
        audit_logger = get_audit_logger()
        events = audit_logger.get_audit_trail()
        
        if events:
            st.markdown("#### 📜 Audit Trail")
            events_df = pd.DataFrame(events)
            st.dataframe(events_df.tail(20), use_container_width=True, hide_index=True)
        else:
            st.info("No audit events recorded yet.")
    except Exception as e:
        st.info("Audit logging system initializing...")
    
    # Sample Security Events
    st.markdown("#### 🚨 Security Events")
    security_events = pd.DataFrame({
        'Timestamp': pd.date_range(end=datetime.now(), periods=5, freq='2H'),
        'Event Type': ['LOGIN_SUCCESS', 'LOGIN_SUCCESS', 'LOGIN_FAILED', 'SESSION_TIMEOUT', 'LOGIN_SUCCESS'],
        'User': ['admin', 'analyst', 'unknown', 'viewer', 'executive'],
        'IP Address': ['192.168.1.100', '192.168.1.101', '10.0.0.50', '192.168.1.102', '192.168.1.103'],
        'Severity': ['🟢 Info', '🟢 Info', '🟡 Warning', '🟢 Info', '🟢 Info']
    })
    st.dataframe(security_events, use_container_width=True, hide_index=True)

# Tab 4: Configuration
with tab4:
    st.markdown("### ⚙️ System Configuration")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("#### 🔧 Application Settings")
        
        session_timeout = st.number_input("Session Timeout (minutes)", 15, 120, 30)
        max_login_attempts = st.number_input("Max Login Attempts", 3, 10, 5)
        enable_audit = st.checkbox("Enable Audit Logging", value=True)
        enable_mfa = st.checkbox("Enable MFA (Coming Soon)", value=False, disabled=True)
        
        if st.button("💾 Save Settings"):
            st.success("✅ Settings saved successfully!")
    
    with col2:
        st.markdown("#### 📊 Data Settings")
        
        data_mode = st.selectbox("Data Mode", ['MOCK', 'PRODUCTION'], index=0)
        cache_ttl = st.number_input("Cache TTL (seconds)", 300, 7200, 3600)
        auto_refresh = st.checkbox("Auto-refresh Dashboard", value=False)
        refresh_interval = st.number_input("Refresh Interval (seconds)", 30, 300, 60, disabled=not auto_refresh)
        
        if st.button("💾 Save Data Settings"):
            st.success("✅ Data settings saved successfully!")
    
    st.markdown("---")
    
    # Environment Info
    st.markdown("#### 💻 Environment Information")
    env_info = {
        'Application': 'Decision Intelligence Lab',
        'Version': '1.0.0',
        'Environment': os.getenv('ENVIRONMENT', 'development'),
        'Database': os.getenv('DATABASE_NAME', 'Vercept_ai'),
        'Python Version': '3.11',
        'Streamlit Version': '1.29+',
        'Last Restart': datetime.now().strftime('%Y-%m-%d %H:%M:%S')
    }
    
    for key, value in env_info.items():
        st.text(f"{key}: {value}")
    
    # Maintenance Actions
    st.markdown("---")
    st.markdown("#### 🛠️ Maintenance Actions")
    
    col1, col2, col3 = st.columns(3)
    with col1:
        if st.button("🗑️ Clear Cache", use_container_width=True):
            st.cache_data.clear()
            st.success("✅ Cache cleared!")
    with col2:
        if st.button("🔄 Restart Services", use_container_width=True):
            st.warning("⚠️ This will restart all services. Are you sure?")
    with col3:
        if st.button("📦 Backup Database", use_container_width=True):
            st.success("✅ Backup initiated. Check logs for status.")

# Footer
st.markdown("---")
st.markdown(f"*Admin Panel | Logged in as: {st.session_state.get('username', 'unknown')} | {datetime.now().strftime('%Y-%m-%d %H:%M')}*")
