# Configuration File for Financial Inclusion Index Dashboard
# Edit this file to customize the dashboard behavior

# ============================================================================
# ARIMA MODEL CONFIGURATION
# ============================================================================

# ARIMA order parameters
# order = (p, d, q)
# p = autoregressive terms (1-3 recommended)
# d = differencing order (0-2, usually 1 for non-stationary data)
# q = moving average terms (1-3 recommended)
ARIMA_ORDER = (1, 1, 1)

# Forecast steps (years to forecast)
FORECAST_STEPS = 6
FORECAST_START_YEAR = 2025
FORECAST_END_YEAR = 2030

# ============================================================================
# DATA PROCESSING CONFIGURATION
# ============================================================================

# Negative indicators - higher values indicate worse outcomes
# These will be inverted (1 - normalized_value) during processing
NEGATIVE_INDICATORS = [
    "Infant Mortality Rate (IMR)",
    "Dropout Rate (%)",
    "Unemployment Rate (%)",
    "Share of Casual Labour (%)"
]

# Column names to look for in input data
STATE_COLUMN = "State"
YEAR_COLUMN = "Year"
INDEX_COLUMN = "Inclusion_Index"

# ============================================================================
# FILE CONFIGURATION
# ============================================================================

# Input files
INPUT_DATA_FILE = "Inclusion data final.xlsx"

# Output files
OUTPUT_INDEX_FILE = "inclusion_index_output.xlsx"
OUTPUT_FORECAST_FILE = "final_inclusion_2030.xlsx"

# ============================================================================
# DASHBOARD CONFIGURATION (Streamlit)
# ============================================================================

# Page configuration
DASHBOARD_TITLE = "📊 India Financial Inclusion Index Dashboard"
DASHBOARD_ICON = "📊"
DASHBOARD_LAYOUT = "wide"

# Sidebar configuration
SHOW_SIDEBAR = True
MAX_STATES_COMPARE = 5

# Color scheme
COLOR_HISTORICAL = "#1f77b4"  # Blue for historical data
COLOR_FORECAST = "#ff7f0e"    # Orange for forecast data
COLOR_SCALE_KPI = "RdYlGn"    # Red-Yellow-Green for KPI breakdown

# Chart defaults
DEFAULT_CHART_HEIGHT = 400
DEFAULT_WIDE_CHART_HEIGHT = 450

# ============================================================================
# INDEX CALCULATION CONFIGURATION
# ============================================================================

# Index range (typically 0-100)
INDEX_MIN = 0
INDEX_MAX = 100

# Normalization method: "minmax" or "zscore"
NORMALIZATION_METHOD = "minmax"

# Show debug information
DEBUG_MODE = False

# ============================================================================
# DISPLAY CONFIGURATION
# ============================================================================

# Number of decimal places to show
DECIMAL_PLACES = 2

# Show/hide different sections
SHOW_NATIONAL_METRICS = True
SHOW_RANKINGS = True
SHOW_KPI_BREAKDOWN = True
SHOW_FORECAST_DETAILS = True
SHOW_STATISTICS = True

# Pagination settings for tables
TABLE_PAGE_SIZE = 10

# ============================================================================
# FORECAST BOUNDS
# ============================================================================

# Ensure forecasts stay within reasonable bounds
MIN_FORECAST_VALUE = 0
MAX_FORECAST_VALUE = 100

# Warn if forecast changes exceed threshold (%)
FORECAST_CHANGE_WARNING = 20  # %

# ============================================================================
# PERFORMANCE TUNING
# ============================================================================

# Cache timeout in seconds (0 = no cache)
CACHE_TIMEOUT = 3600  # 1 hour

# Maximum number of states to process at once
MAX_BATCH_SIZE = 50

# Show progress bar for long operations
SHOW_PROGRESS_BAR = True

# ============================================================================
# EXPORT CONFIGURATION
# ============================================================================

# Export format options
EXPORT_FORMATS = ["xlsx", "csv", "json"]

# Export directory
EXPORT_DIRECTORY = "./exports"

# ============================================================================
# ADVANCED SETTINGS
# ============================================================================

# Enable experimental features
EXPERIMENTAL_FEATURES = False

# Enable ML model export
EXPORT_MODELS = False

# Model export directory
MODEL_EXPORT_DIR = "./models"

# Enable API mode (for future integration)
API_MODE = False

# Enable real-time data updates
REAL_TIME_UPDATES = False
