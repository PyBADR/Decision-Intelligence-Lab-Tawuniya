"""
Tawuniya Insurance - Chart Themes and Visualization Configuration
Decision Intelligence Lab Platform
"""
from typing import Dict, List, Any

# =============================================================================
# TAWUNIYA COLOR PALETTES
# =============================================================================

# Primary Corporate Colors
TAWUNIYA_COLORS: Dict[str, str] = {
    "primary": "#1B4B8C",       # Tawuniya Blue
    "secondary": "#00A651",     # Success Green
    "accent": "#FF6B35",        # Warning Orange
    "danger": "#DC3545",        # Danger Red
    "info": "#17A2B8",          # Info Cyan
    "warning": "#FFC107",       # Warning Yellow
    "dark": "#2C3E50",          # Dark Gray
    "light": "#F8F9FA",         # Light Gray
    "white": "#FFFFFF",
    "muted": "#6C757D"
}

# Sequential Color Palette (for gradients)
TAWUNIYA_SEQUENTIAL: List[str] = [
    "#E8F4FD", "#B8D4F0", "#88B4E3", "#5894D6",
    "#2874C9", "#1B4B8C", "#143A6D", "#0D294E"
]

# Diverging Color Palette
TAWUNIYA_DIVERGING: List[str] = [
    "#DC3545", "#E85D6B", "#F48591", "#F8F9FA",
    "#7BC88F", "#4DAF6A", "#00A651"
]

# Categorical Color Palette
TAWUNIYA_CATEGORICAL: List[str] = [
    "#1B4B8C",  # Blue
    "#00A651",  # Green
    "#FF6B35",  # Orange
    "#9B59B6",  # Purple
    "#E74C3C",  # Red
    "#3498DB",  # Light Blue
    "#F39C12",  # Yellow
    "#1ABC9C",  # Teal
    "#E91E63",  # Pink
    "#795548"   # Brown
]

# Risk Level Colors
RISK_COLORS: Dict[str, str] = {
    "low": "#00A651",       # Green
    "medium": "#FFC107",    # Yellow
    "high": "#FF6B35",      # Orange
    "critical": "#DC3545"   # Red
}

# Status Colors
STATUS_COLORS: Dict[str, str] = {
    "approved": "#00A651",
    "pending": "#FFC107",
    "rejected": "#DC3545",
    "processing": "#17A2B8",
    "completed": "#1B4B8C"
}

# =============================================================================
# PLOTLY CHART TEMPLATES
# =============================================================================

PLOTLY_TEMPLATE: Dict[str, Any] = {
    "layout": {
        "font": {
            "family": "Segoe UI, Arial, sans-serif",
            "size": 12,
            "color": "#2C3E50"
        },
        "title": {
            "font": {
                "size": 18,
                "color": "#1B4B8C"
            },
            "x": 0.5,
            "xanchor": "center"
        },
        "paper_bgcolor": "#FFFFFF",
        "plot_bgcolor": "#F8F9FA",
        "colorway": TAWUNIYA_CATEGORICAL,
        "hovermode": "closest",
        "hoverlabel": {
            "bgcolor": "#FFFFFF",
            "font_size": 12,
            "font_family": "Segoe UI, Arial, sans-serif"
        },
        "legend": {
            "bgcolor": "rgba(255,255,255,0.8)",
            "bordercolor": "#E0E0E0",
            "borderwidth": 1
        },
        "xaxis": {
            "gridcolor": "#E0E0E0",
            "linecolor": "#2C3E50",
            "tickfont": {"size": 11}
        },
        "yaxis": {
            "gridcolor": "#E0E0E0",
            "linecolor": "#2C3E50",
            "tickfont": {"size": 11}
        }
    }
}

# =============================================================================
# CHART CONFIGURATION PRESETS
# =============================================================================

KPI_CARD_STYLE: Dict[str, Any] = {
    "background_color": "#FFFFFF",
    "border_radius": "10px",
    "box_shadow": "0 2px 4px rgba(0,0,0,0.1)",
    "padding": "20px",
    "border_left": "4px solid #1B4B8C"
}

CHART_HEIGHT: Dict[str, int] = {
    "small": 250,
    "medium": 350,
    "large": 450,
    "full": 600
}

# Pie Chart Configuration
PIE_CHART_CONFIG: Dict[str, Any] = {
    "hole": 0.4,  # Donut style
    "textposition": "inside",
    "textinfo": "percent+label",
    "marker": {
        "colors": TAWUNIYA_CATEGORICAL,
        "line": {"color": "#FFFFFF", "width": 2}
    }
}

# Bar Chart Configuration
BAR_CHART_CONFIG: Dict[str, Any] = {
    "marker": {
        "color": TAWUNIYA_COLORS["primary"],
        "line": {"color": "#FFFFFF", "width": 1}
    },
    "opacity": 0.9
}

# Line Chart Configuration
LINE_CHART_CONFIG: Dict[str, Any] = {
    "mode": "lines+markers",
    "line": {
        "width": 3,
        "color": TAWUNIYA_COLORS["primary"]
    },
    "marker": {
        "size": 8,
        "color": TAWUNIYA_COLORS["primary"]
    }
}

# Gauge Chart Configuration
GAUGE_CONFIG: Dict[str, Any] = {
    "axis": {"range": [0, 100]},
    "bar": {"color": TAWUNIYA_COLORS["primary"]},
    "steps": [
        {"range": [0, 30], "color": "#E8F4FD"},
        {"range": [30, 70], "color": "#88B4E3"},
        {"range": [70, 100], "color": "#1B4B8C"}
    ],
    "threshold": {
        "line": {"color": "#DC3545", "width": 4},
        "thickness": 0.75,
        "value": 80
    }
}

# =============================================================================
# HELPER FUNCTIONS
# =============================================================================

def get_risk_color(risk_level: str) -> str:
    """Get color for risk level"""
    return RISK_COLORS.get(risk_level.lower(), TAWUNIYA_COLORS["muted"])

def get_status_color(status: str) -> str:
    """Get color for status"""
    return STATUS_COLORS.get(status.lower(), TAWUNIYA_COLORS["muted"])

def get_trend_color(value: float) -> str:
    """Get color based on trend value (positive/negative)"""
    if value > 0:
        return TAWUNIYA_COLORS["secondary"]  # Green for positive
    elif value < 0:
        return TAWUNIYA_COLORS["danger"]     # Red for negative
    return TAWUNIYA_COLORS["muted"]          # Gray for neutral

def format_currency(value: float, currency: str = "SAR") -> str:
    """Format value as Saudi Riyal currency"""
    return f"{currency} {value:,.2f}"

def format_percentage(value: float, decimals: int = 1) -> str:
    """Format value as percentage"""
    return f"{value:.{decimals}f}%"
