"""
Tawuniya Insurance - Corporate Settings and Configuration
Decision Intelligence Lab Platform
"""
import os
from typing import Dict, List, Any
from dataclasses import dataclass
from enum import Enum

# =============================================================================
# TAWUNIYA CORPORATE BRANDING
# =============================================================================

@dataclass
class TawuniyaBranding:
    """Tawuniya Insurance Corporate Branding"""
    COMPANY_NAME: str = "Tawuniya Insurance"
    COMPANY_NAME_AR: str = "التعاونية للتأمين"
    PROJECT_NAME: str = "Decision Intelligence Lab"
    PROJECT_NAME_AR: str = "مختبر الذكاء القراري"
    TAGLINE: str = "Advanced Analytics for Intelligent Insurance Decisions"
    TAGLINE_AR: str = "تحليلات متقدمة لقرارات تأمينية ذكية"
    VERSION: str = "2.0.0"
    
    # Corporate Colors
    PRIMARY_COLOR: str = "#1B4B8C"      # Tawuniya Blue
    SECONDARY_COLOR: str = "#00A651"    # Success Green
    ACCENT_COLOR: str = "#FF6B35"       # Warning Orange
    DANGER_COLOR: str = "#DC3545"       # Danger Red
    TEXT_COLOR: str = "#2C3E50"         # Dark Gray
    BACKGROUND_COLOR: str = "#F8F9FA"   # Light Gray
    CARD_BACKGROUND: str = "#FFFFFF"    # White
    
    # Logo paths
    LOGO_PATH: str = "assets/images/tawuniya_logo.png"
    FAVICON_PATH: str = "assets/images/icons/favicon.ico"


class PolicyType(Enum):
    """Insurance Policy Types"""
    HEALTH = "Health Insurance"
    MOTOR = "Motor Insurance"
    PROPERTY = "Property Insurance"
    TRAVEL = "Travel Insurance"
    LIFE = "Life Insurance"
    MARINE = "Marine Insurance"
    ENGINEERING = "Engineering Insurance"
    LIABILITY = "Liability Insurance"


class RiskCategory(Enum):
    """Risk Categories"""
    LOW = "Low"
    MEDIUM = "Medium"
    HIGH = "High"
    CRITICAL = "Critical"


class CustomerSegment(Enum):
    """Customer Segments"""
    INDIVIDUAL = "Individual"
    CORPORATE = "Corporate"
    SME = "SME"
    GOVERNMENT = "Government"
    VIP = "VIP"


# =============================================================================
# SAUDI ARABIA SPECIFIC SETTINGS
# =============================================================================

SAUDI_REGIONS: List[Dict[str, Any]] = [
    {"name": "Riyadh", "name_ar": "الرياض", "code": "RUH", "population": 8000000},
    {"name": "Makkah", "name_ar": "مكة المكرمة", "code": "MKH", "population": 9000000},
    {"name": "Eastern Province", "name_ar": "المنطقة الشرقية", "code": "DMM", "population": 5000000},
    {"name": "Asir", "name_ar": "عسير", "code": "AHB", "population": 2200000},
    {"name": "Jazan", "name_ar": "جازان", "code": "GIZ", "population": 1600000},
    {"name": "Medina", "name_ar": "المدينة المنورة", "code": "MED", "population": 2100000},
    {"name": "Al-Qassim", "name_ar": "القصيم", "code": "QAS", "population": 1400000},
    {"name": "Tabuk", "name_ar": "تبوك", "code": "TUU", "population": 900000},
    {"name": "Hail", "name_ar": "حائل", "code": "HAS", "population": 700000},
    {"name": "Northern Borders", "name_ar": "الحدود الشمالية", "code": "RAE", "population": 400000},
    {"name": "Al-Jouf", "name_ar": "الجوف", "code": "AJF", "population": 500000},
    {"name": "Al Bahah", "name_ar": "الباحة", "code": "ABT", "population": 500000},
    {"name": "Najran", "name_ar": "نجران", "code": "EAM", "population": 600000},
]

SAUDI_CITIES: List[str] = [
    "Riyadh", "Jeddah", "Makkah", "Medina", "Dammam", "Khobar", "Dhahran",
    "Tabuk", "Abha", "Taif", "Buraidah", "Khamis Mushait", "Hail", "Najran",
    "Jubail", "Yanbu", "Al Ahsa", "Jazan", "Sakaka", "Arar"
]

# Currency and Locale
CURRENCY: str = "SAR"
CURRENCY_SYMBOL: str = "﷼"
CURRENCY_NAME: str = "Saudi Riyal"
LOCALE: str = "ar_SA"
TIMEZONE: str = "Asia/Riyadh"

# Regulatory
REGULATORY_BODY: str = "SAMA"
REGULATORY_BODY_FULL: str = "Saudi Arabian Monetary Authority"
REGULATORY_BODY_AR: str = "مؤسسة النقد العربي السعودي"

# =============================================================================
# APPLICATION SETTINGS
# =============================================================================

APP_SETTINGS: Dict[str, Any] = {
    "title": "Decision Intelligence Lab | Tawuniya",
    "page_icon": "🏢",
    "layout": "wide",
    "initial_sidebar_state": "expanded",
    "menu_items": {
        "Get Help": "https://tawuniya.com.sa/support",
        "Report a bug": "https://github.com/tawuniya/decision-lab/issues",
        "About": "Decision Intelligence Lab - Tawuniya Insurance Analytics Platform v2.0"
    }
}

# Language Support
LANGUAGES: Dict[str, str] = {
    "en": "English",
    "ar": "العربية"
}

DEFAULT_LANGUAGE: str = "en"
RTL_SUPPORT: bool = True

# =============================================================================
# INSURANCE METRICS CONFIGURATION
# =============================================================================

KPI_THRESHOLDS: Dict[str, Dict[str, float]] = {
    "claims_ratio": {
        "excellent": 0.50,
        "good": 0.65,
        "warning": 0.80,
        "critical": 1.00
    },
    "customer_satisfaction": {
        "excellent": 4.5,
        "good": 4.0,
        "warning": 3.5,
        "critical": 3.0
    },
    "risk_score": {
        "low": 30,
        "medium": 60,
        "high": 80,
        "critical": 100
    },
    "fraud_probability": {
        "low": 0.10,
        "medium": 0.30,
        "high": 0.60,
        "critical": 0.80
    }
}

# Premium Ranges (SAR)
PREMIUM_RANGES: Dict[str, Dict[str, int]] = {
    "health": {"min": 2000, "max": 50000, "avg": 8500},
    "motor": {"min": 1000, "max": 15000, "avg": 3500},
    "property": {"min": 5000, "max": 100000, "avg": 25000},
    "travel": {"min": 100, "max": 2000, "avg": 500},
    "life": {"min": 3000, "max": 80000, "avg": 15000}
}

# =============================================================================
# USER ROLES AND PERMISSIONS
# =============================================================================

USER_ROLES: Dict[str, Dict[str, Any]] = {
    "admin": {
        "name": "Administrator",
        "name_ar": "مدير النظام",
        "permissions": ["all"],
        "dashboard_access": ["all"],
        "can_export": True,
        "can_modify": True
    },
    "executive": {
        "name": "Executive",
        "name_ar": "تنفيذي",
        "permissions": ["view", "export", "reports"],
        "dashboard_access": ["executive", "financial", "regulatory"],
        "can_export": True,
        "can_modify": False
    },
    "analyst": {
        "name": "Analyst",
        "name_ar": "محلل",
        "permissions": ["view", "analyze", "export"],
        "dashboard_access": ["claims", "risk", "health", "predictive"],
        "can_export": True,
        "can_modify": False
    },
    "underwriter": {
        "name": "Underwriter",
        "name_ar": "مكتتب",
        "permissions": ["view", "risk_assess"],
        "dashboard_access": ["risk", "claims"],
        "can_export": False,
        "can_modify": False
    },
    "viewer": {
        "name": "Viewer",
        "name_ar": "مشاهد",
        "permissions": ["view"],
        "dashboard_access": ["executive"],
        "can_export": False,
        "can_modify": False
    }
}

# Demo Users
DEMO_USERS: Dict[str, Dict[str, str]] = {
    "admin": {"password": "tawuniya2025", "role": "admin", "name": "System Administrator"},
    "executive": {"password": "exec2025", "role": "executive", "name": "Mohammed Al-Rashid"},
    "analyst": {"password": "analyst2025", "role": "analyst", "name": "Sara Al-Fahad"},
    "underwriter": {"password": "under2025", "role": "underwriter", "name": "Ahmed Al-Otaibi"},
    "viewer": {"password": "view2025", "role": "viewer", "name": "Fatima Al-Harbi"}
}

# =============================================================================
# DATABASE CONFIGURATION
# =============================================================================

DATABASE_CONFIG: Dict[str, Any] = {
    "host": os.getenv("DB_HOST", "localhost"),
    "port": int(os.getenv("DB_PORT", 5432)),
    "database": os.getenv("DB_NAME", "decision_intelligence_lab"),
    "username": os.getenv("DB_USER", "postgres"),
    "password": os.getenv("DB_PASSWORD", "Verset2025"),
    "schema": "tawuniya"
}

# =============================================================================
# EXPORT SETTINGS
# =============================================================================

EXPORT_FORMATS: List[str] = ["CSV", "Excel", "PDF", "JSON"]
REPORT_TEMPLATES: List[str] = [
    "Executive Summary",
    "Claims Analysis Report",
    "Risk Assessment Report",
    "Financial Performance Report",
    "SAMA Compliance Report",
    "Customer Segmentation Report"
]

# =============================================================================
# TAWUNIYA SETTINGS CLASS (Main Export)
# =============================================================================

class TawuniyaSettings:
    """Main settings class for Tawuniya Decision Intelligence Lab"""
    
    # Saudi Regions
    SAUDI_REGIONS: List[str] = [
        "Riyadh", "Makkah", "Eastern Province", "Asir", "Jazan", 
        "Medina", "Al-Qassim", "Tabuk", "Hail", "Najran",
        "Al-Jouf", "Northern Borders", "Al Bahah"
    ]
    
    # Policy Types
    POLICY_TYPES: List[str] = ["Health", "Motor", "Property", "Travel"]
    
    # Risk Categories
    RISK_CATEGORIES: Dict[str, str] = {
        "High": "#DC3545",
        "Medium": "#FF6B35",
        "Low": "#00A651"
    }
    
    # User Roles
    USER_ROLES: List[str] = ["admin", "executive", "analyst", "underwriter", "viewer"]
    
    # Branding
    PRIMARY_COLOR: str = "#1B4B8C"
    SECONDARY_COLOR: str = "#00A651"
    ACCENT_COLOR: str = "#FF6B35"
    
    # KPI Thresholds
    KPI_THRESHOLDS: Dict[str, Dict[str, float]] = {
        "solvency_ratio": {"min": 100, "target": 150, "excellent": 200},
        "loss_ratio": {"excellent": 60, "target": 70, "max": 85},
        "claims_ratio": {"excellent": 25, "target": 35, "max": 50}
    }
