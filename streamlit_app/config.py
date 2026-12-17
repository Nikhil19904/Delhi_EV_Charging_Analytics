
# ==========================================
# DELHI EV ANALYTICS - DESIGN CONFIGURATION
# ==========================================

APP_NAME = "Delhi EV Analytics"
APP_TAGLINE = "EV Infrastructure Intelligence Platform"

# Theme Colors
COLORS = {
    "background": "#0B1220",
    "surface": "#111C2E",
    "card": "#172337",
    "primary": "#34D399",
    "secondary": "#38BDF8",
    "text": "#F8FAFC",
    "muted": "#94A3B8",
    "border": "#263449",
    "danger": "#F87171",
    "warning": "#FBBF24",
}

# Dashboard Configuration
PAGE_CONFIG = {
    "page_title": APP_NAME,
    "page_icon": "⚡",
    "layout": "wide",
    "initial_sidebar_state": "expanded",
}

# Database Configuration
DATABASE = {
    "host": "localhost",
    "port": 3306,
    "database": "delhi_ev_analytics",
}

# Data Configuration
CORE_TABLE = "vw_delhi_core"

# Chart Configuration
CHART_CONFIG = {
    "template": "plotly_dark",
    "displayModeBar": False,
}
