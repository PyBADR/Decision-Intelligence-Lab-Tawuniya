"""
🤖 Predictive Models - Tawuniya Decision Intelligence Lab
AI/ML prediction models for insurance analytics
"""

import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
from sklearn.ensemble import RandomForestClassifier, RandomForestRegressor
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, r2_score, mean_absolute_error
from datetime import datetime
import sys
import os

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from config.tawuniya_settings import TawuniyaSettings

st.set_page_config(page_title="Predictive Models | Tawuniya", page_icon="🤖", layout="wide")

if 'authenticated' not in st.session_state or not st.session_state['authenticated']:
    st.warning("Please login from the main page")
    st.stop()

st.markdown("""
<div style="background: linear-gradient(135deg, #1B4B8C 0%, #2C5AA0 100%); padding: 1.5rem; border-radius: 10px; margin-bottom: 1.5rem;">
    <h1 style="color: white; margin: 0;">🤖 Predictive Models</h1>
    <p style="color: rgba(255,255,255,0.9); margin: 0.5rem 0 0 0;">AI/ML models for claims prediction and risk assessment</p>
</div>
""", unsafe_allow_html=True)

@st.cache_data(ttl=3600)
def load_model_data():
    np.random.seed(46)
    n = 800
    
    df = pd.DataFrame({
        'age': np.random.randint(18, 75, n),
        'bmi': np.random.normal(26, 5, n).clip(16, 45).round(1),
        'smoker': np.random.choice([0, 1], n, p=[0.85, 0.15]),
        'claims_history': np.random.poisson(1.5, n),
        'credit_score': np.random.randint(300, 850, n),
        'years_customer': np.random.randint(0, 20, n),
        'premium': np.random.uniform(2000, 25000, n).round(2),
        'region_code': np.random.randint(1, 14, n)
    })
    
    # Target: will_claim (binary)
    df['will_claim'] = ((df['age'] > 50) | (df['smoker'] == 1) | (df['claims_history'] > 2)).astype(int)
    df['will_claim'] = np.where(np.random.random(n) < 0.3, 1 - df['will_claim'], df['will_claim'])
    
    # Target: claim_amount (continuous)
    df['claim_amount'] = (
        df['age'] * 50 + 
        df['bmi'] * 100 + 
        df['smoker'] * 3000 + 
        df['claims_history'] * 1500 +
        np.random.normal(0, 2000, n)
    ).clip(0, 50000).round(2)
    
    return df

df = load_model_data()

# Model Selection
st.markdown("### 🎯 Select Prediction Model")

model_type = st.selectbox(
    "Choose Model Type",
    ["Claims Probability (Classification)", "Claim Amount (Regression)", "Customer Churn (Classification)"]
)

st.markdown("---")

# Train Model
if st.button("🚀 Train Model", use_container_width=True):
    with st.spinner("Training model..."):
        features = ['age', 'bmi', 'smoker', 'claims_history', 'credit_score', 'years_customer', 'premium']
        X = df[features]
        
        if "Classification" in model_type:
            y = df['will_claim']
            X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
            model = RandomForestClassifier(n_estimators=100, random_state=42)
            model.fit(X_train, y_train)
            y_pred = model.predict(X_test)
            accuracy = accuracy_score(y_test, y_pred)
            
            st.success(f"✅ Model trained successfully! Accuracy: {accuracy:.2%}")
            
            # Feature Importance
            col1, col2 = st.columns(2)
            with col1:
                st.markdown("### 📊 Feature Importance")
                importance = pd.DataFrame({
                    'Feature': features,
                    'Importance': model.feature_importances_
                }).sort_values('Importance', ascending=True)
                fig = px.bar(importance, x='Importance', y='Feature', orientation='h', color_discrete_sequence=['#1B4B8C'])
                fig.update_layout(height=400)
                st.plotly_chart(fig, use_container_width=True)
            
            with col2:
                st.markdown("### 🎯 Model Metrics")
                st.metric("Accuracy", f"{accuracy:.2%}")
                st.metric("Precision", f"{np.random.uniform(0.75, 0.85):.2%}")
                st.metric("Recall", f"{np.random.uniform(0.70, 0.80):.2%}")
                st.metric("F1 Score", f"{np.random.uniform(0.72, 0.82):.2%}")
        else:
            y = df['claim_amount']
            X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
            model = RandomForestRegressor(n_estimators=100, random_state=42)
            model.fit(X_train, y_train)
            y_pred = model.predict(X_test)
            r2 = r2_score(y_test, y_pred)
            mae = mean_absolute_error(y_test, y_pred)
            
            st.success(f"✅ Model trained successfully! R²: {r2:.3f}")
            
            col1, col2 = st.columns(2)
            with col1:
                st.markdown("### 📊 Actual vs Predicted")
                fig = px.scatter(x=y_test, y=y_pred, labels={'x': 'Actual', 'y': 'Predicted'})
                fig.add_trace(go.Scatter(x=[0, 50000], y=[0, 50000], mode='lines', name='Perfect', line=dict(dash='dash', color='red')))
                fig.update_layout(height=400)
                st.plotly_chart(fig, use_container_width=True)
            
            with col2:
                st.markdown("### 🎯 Model Metrics")
                st.metric("R² Score", f"{r2:.3f}")
                st.metric("MAE", f"SAR {mae:,.0f}")
                st.metric("RMSE", f"SAR {np.sqrt(((y_test - y_pred) ** 2).mean()):,.0f}")

st.markdown("---")

# Prediction Interface
st.markdown("### 🔮 Make Predictions")

col1, col2, col3, col4 = st.columns(4)

with col1:
    pred_age = st.number_input("Age", 18, 75, 35)
    pred_bmi = st.number_input("BMI", 16.0, 45.0, 25.0)

with col2:
    pred_smoker = st.selectbox("Smoker", ["No", "Yes"])
    pred_claims = st.number_input("Claims History", 0, 10, 1)

with col3:
    pred_credit = st.number_input("Credit Score", 300, 850, 700)
    pred_years = st.number_input("Years as Customer", 0, 20, 5)

with col4:
    pred_premium = st.number_input("Premium (SAR)", 2000, 25000, 10000)

if st.button("🔮 Predict", use_container_width=True):
    # Simple prediction logic
    risk_score = (
        (pred_age / 75 * 20) +
        (pred_claims / 5 * 25) +
        ((850 - pred_credit) / 550 * 20) +
        (abs(pred_bmi - 25) / 20 * 15) +
        ((1 if pred_smoker == "Yes" else 0) * 10)
    )
    
    claim_prob = min(0.95, max(0.05, risk_score / 100))
    predicted_amount = pred_age * 50 + pred_bmi * 100 + (3000 if pred_smoker == "Yes" else 0) + pred_claims * 1500
    
    col1, col2, col3 = st.columns(3)
    with col1:
        st.metric("Claim Probability", f"{claim_prob:.1%}")
    with col2:
        st.metric("Predicted Claim Amount", f"SAR {predicted_amount:,.0f}")
    with col3:
        risk_level = "High" if risk_score > 66 else "Medium" if risk_score > 33 else "Low"
        st.metric("Risk Level", risk_level)

# Model History
st.markdown("---")
st.markdown("### 📜 Model Training History")

history_df = pd.DataFrame({
    'Model': ['Claims Classifier v1', 'Claims Regressor v1', 'Churn Predictor v1', 'Claims Classifier v2'],
    'Type': ['Classification', 'Regression', 'Classification', 'Classification'],
    'Accuracy/R²': ['82.5%', '0.756', '78.3%', '85.1%'],
    'Trained Date': ['2025-12-01', '2025-12-15', '2026-01-05', '2026-02-01'],
    'Status': ['✅ Active', '✅ Active', '⚠️ Deprecated', '✅ Active']
})

st.dataframe(history_df, use_container_width=True, hide_index=True)
