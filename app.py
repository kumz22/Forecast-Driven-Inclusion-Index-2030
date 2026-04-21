import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import json
from state_fundamentals import STATE_FUNDAMENTALS
from india_map import INDIA_GEOJSON

# Set page config
st.set_page_config(
    page_title="Forecast-Driven Inclusion Index 2030",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ============= PROFESSIONAL DARK THEME CSS =============
st.markdown("""
    <style>
    /* Professional Dark Theme - Enhanced Color Palette */
    :root {
        --primary: linear-gradient(135deg, #1E3A8A 0%, #3B82F6 100%);
        --accent: linear-gradient(135deg, #06B6D4 0%, #0891B2 100%);
        --success: linear-gradient(135deg, #10B981 0%, #059669 100%);
        --warning: linear-gradient(135deg, #F59E0B 0%, #D97706 100%);
        --danger: linear-gradient(135deg, #EF4444 0%, #DC2626 100%);
        --info: linear-gradient(135deg, #8B5CF6 0%, #7C3AED 100%);
        --neutral: linear-gradient(135deg, #6B7280 0%, #4B5563 100%);
    }
    
    * { 
        color-scheme: dark;
    }
    
    .main { 
        background: linear-gradient(135deg, #0F172A 0%, #1E293B 100%) !important;
    }
    
    [data-testid="stAppViewContainer"] {
        background: linear-gradient(135deg, #0F172A 0%, #1E293B 100%) !important;
    }
    
    [data-testid="stSidebarContent"] {
        background: linear-gradient(180deg, #1E293B 0%, #334155 100%) !important;
    }
    
    .main-header {
        background: linear-gradient(135deg, #1E3A8A 0%, #3B82F6 50%, #06B6D4 100%);
        color: white;
        padding: 3rem;
        border-radius: 20px;
        margin-bottom: 2.5rem;
        text-align: center;
        box-shadow: 0 20px 60px rgba(30, 58, 138, 0.3);
        border: 2px solid rgba(6, 182, 212, 0.3);
        position: relative;
        overflow: hidden;
    }
    
    .main-header::before {
        content: '';
        position: absolute;
        top: -50%;
        right: -50%;
        width: 100%;
        height: 100%;
        background: radial-gradient(circle, rgba(255,255,255,0.05) 1px, transparent 1px);
        background-size: 20px 20px;
    }
    
    .main-header h1 {
        font-size: 3em;
        font-weight: 800;
        text-shadow: 0 4px 20px rgba(0,0,0,0.5);
        position: relative;
        z-index: 1;
        letter-spacing: 1px;
    }
    
    .main-header h3 {
        font-weight: 300 !important;
        letter-spacing: 0.5px;
    }
    
    .metric-card {
        background: linear-gradient(135deg, #1E293B 0%, #334155 100%);
        color: #F1F5F9;
        padding: 1.8rem;
        border-radius: 15px;
        box-shadow: 0 10px 30px rgba(6, 182, 212, 0.1);
        border-left: 5px solid #06B6D4;
        margin: 0.8rem 0;
        transition: all 0.3s ease;
    }
    
    .metric-card:hover {
        transform: translateY(-5px);
        box-shadow: 0 20px 40px rgba(6, 182, 212, 0.2);
        border-left-color: #10B981;
        background: linear-gradient(135deg, #334155 0%, #475569 100%);
    }
    
    .state-info-card {
        background: linear-gradient(135deg, #1E3A8A 0%, #3B82F6 50%, #1E40AF 100%);
        color: #F1F5F9;
        padding: 2rem;
        border-radius: 18px;
        margin: 1.2rem 0;
        box-shadow: 0 15px 40px rgba(30, 58, 138, 0.2);
        border: 2px solid rgba(6, 182, 212, 0.2);
        position: relative;
        overflow: hidden;
    }
    
    .state-info-card::before {
        content: '';
        position: absolute;
        top: -50%;
        right: -10%;
        width: 300px;
        height: 300px;
        background: rgba(6, 182, 212, 0.08);
        border-radius: 50%;
        pointer-events: none;
    }
    
    .fundamental-card {
        background: linear-gradient(135deg, #1E40AF 0%, #1E3A8A 50%, #1E293B 100%);
        color: #F1F5F9;
        padding: 2rem;
        border-radius: 18px;
        margin: 1.2rem 0;
        box-shadow: 0 15px 40px rgba(30, 58, 138, 0.15);
        border: 2px solid rgba(6, 182, 212, 0.15);
        position: relative;
        overflow: hidden;
    }
    
    .fundamental-card::after {
        content: '';
        position: absolute;
        bottom: -100px;
        left: -100px;
        width: 300px;
        height: 300px;
        background: radial-gradient(circle, rgba(6, 182, 212, 0.05) 1px, transparent 1px);
        background-size: 15px 15px;
    }
    
    .forecast-card {
        background: linear-gradient(135deg, #1E3A8A 0%, #1E40AF 50%, #1E293B 100%);
        color: #F1F5F9;
        padding: 2rem;
        border-radius: 18px;
        margin: 1.2rem 0;
        box-shadow: 0 15px 40px rgba(30, 58, 138, 0.15);
        border: 2px solid rgba(6, 182, 212, 0.15);
    }
    
    .kpi-showcase {
        display: grid;
        grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
        gap: 1.5rem;
        margin: 2rem 0;
    }
    
    .kpi-box {
        background: linear-gradient(135deg, #1E3A8A 0%, #3B82F6 100%);
        color: #06B6D4;
        padding: 1.5rem;
        border-radius: 12px;
        text-align: center;
        box-shadow: 0 8px 20px rgba(6, 182, 212, 0.15);
        transition: all 0.3s ease;
        border: 1px solid rgba(6, 182, 212, 0.2);
    }
    
    .kpi-box:hover {
        transform: scale(1.05) translateY(-3px);
        box-shadow: 0 12px 30px rgba(6, 182, 212, 0.3);
        background: linear-gradient(135deg, #3B82F6 0%, #1E3A8A 100%);
        border-color: rgba(16, 185, 129, 0.4);
    }
    
    .kpi-box h3 { 
        margin: 0.5rem 0; 
        font-size: 2.5em; 
        color: #10B981;
        font-weight: 700;
    }
    
    .kpi-box p { 
        margin: 0; 
        font-size: 0.9em; 
        opacity: 0.85; 
        color: #CBD5E1;
    }
    
    .tab-content {
        background: linear-gradient(135deg, #1E293B 0%, #334155 100%);
        color: #F1F5F9;
        padding: 2.5rem;
        border-radius: 20px;
        margin: 1.5rem 0;
        box-shadow: 0 10px 40px rgba(6, 182, 212, 0.1);
        border-top: 4px solid;
        border-image: linear-gradient(90deg, #06B6D4, #10B981, #3B82F6) 1;
    }
    
    .map-container {
        background: linear-gradient(135deg, #1E293B 0%, #334155 100%);
        color: #F1F5F9;
        padding: 1.5rem;
        border-radius: 15px;
        box-shadow: 0 10px 30px rgba(6, 182, 212, 0.12);
        margin: 1.5rem 0;
        border: 3px solid rgba(6, 182, 212, 0.2);
    }
    
    .stat-row {
        display: grid;
        grid-template-columns: repeat(auto-fit, minmax(150px, 1fr));
        gap: 1rem;
        margin: 1.5rem 0;
    }
    
    .stat-item {
        background: linear-gradient(135deg, #1E3A8A 0%, #3B82F6 100%);
        color: #06B6D4;
        padding: 1.2rem;
        border-radius: 12px;
        text-align: center;
        box-shadow: 0 5px 15px rgba(6, 182, 212, 0.15);
        border: 1px solid rgba(6, 182, 212, 0.15);
        transition: all 0.3s ease;
    }
    
    .stat-item:hover {
        box-shadow: 0 8px 25px rgba(6, 182, 212, 0.25);
        transform: translateY(-2px);
    }
    
    .stat-item h4 { 
        margin: 0.5rem 0; 
        font-size: 0.85em; 
        opacity: 0.85;
        color: #CBD5E1;
    }
    
    .stat-item p { 
        margin: 0; 
        font-size: 1.8em; 
        font-weight: bold; 
        color: #10B981;
    }
    
    .comparison-chart { margin: 2rem 0; }
    
    .button-custom {
        background: linear-gradient(135deg, #06B6D4 0%, #0891B2 100%);
        color: #0F172A !important;
        padding: 10px 20px;
        border-radius: 8px;
        border: none;
        font-weight: 600;
    }
    
    .button-custom:hover {
        background: linear-gradient(135deg, #10B981 0%, #059669 100%);
    }
    
    hr { 
        border: 1px solid rgba(6, 182, 212, 0.2) !important;
    }
    
    /* Text styling for dark mode */
    h1, h2, h3, h4, h5, h6 {
        color: #F1F5F9 !important;
    }
    
    p, span, label {
        color: #CBD5E1 !important;
    }
    
    /* Streamlit specific overrides */
    .stMarkdown, .stText {
        color: #F1F5F9 !important;
    }
    
    .stSelectbox, .stTextInput, .stNumberInput {
        background-color: #334155 !important;
        color: #F1F5F9 !important;
        border: 1px solid rgba(6, 182, 212, 0.2) !important;
    }
    
    .stMetric {
        background: linear-gradient(135deg, #1E293B 0%, #334155 100%);
        padding: 1.2rem;
        border-radius: 12px;
        border: 1px solid rgba(6, 182, 212, 0.15);
        box-shadow: 0 5px 15px rgba(6, 182, 212, 0.1);
    }
    </style>
""", unsafe_allow_html=True)

# ============= LOAD DATA =============
@st.cache_data
def load_data():
    df = pd.read_excel("final_inclusion_2030.xlsx")
    kpi_df = pd.read_excel("inclusion_index_output.xlsx")
    kpi_original_df = pd.read_excel("Inclusion data final.xlsx")
    validation_df = pd.read_excel("forecast_validation.xlsx")
    convergence_df = pd.read_excel("state_convergence.xlsx")
    return df, kpi_df, kpi_original_df, validation_df, convergence_df

# ============= NORMALIZATION FUNCTION =============
@st.cache_data
def normalize_kpi_values(kpi_df):
    """Normalize only KPI values that are NOT already in 0-100% scale"""
    df_normalized = kpi_df.copy()
    
    # Negative indicators - lower is better, so we invert them
    negative_indicators = [
        "Infant Mortality Rate (IMR)",
        "Unemployment Rate (%)",
        "Share of Casual Labour (%)"
    ]
    
    # Columns that are already in 0-100% scale (keep as-is, but cap at 95%)
    percentage_columns = [
        "Female Literacy Rate (%)",
        "Female Labour Force Participation Rate (%)",
        "% Women with Own Bank Account",
        "% Households Covered by Health Insurance",
        "Literacy Rate (%)",
        "Gross Enrolment Ratio (GER) (%)",
        "Dropout Rate (%)",
        "% Households with Bank Account",
        "Credit-Deposit Ratio (%)",
        "Labour Force Participation Rate (LFPR) (%)"
    ]
    
    numeric_cols = df_normalized.select_dtypes(include=['number']).columns
    
    for col in numeric_cols:
        # Skip State and Year columns
        if col in ["State", "Year"]:
            continue
        
        # If column is already a percentage, keep it as-is but cap at 95%
        if col in percentage_columns:
            df_normalized[col] = df_normalized[col].apply(lambda x: min(x, 95.0))
            continue
        
        # Otherwise, normalize it to 0-100 scale
        if col in negative_indicators:
            # For negative indicators: normalize as (max - value) / (max - min) * 100
            min_val = df_normalized[col].min()
            max_val = df_normalized[col].max()
            if max_val > min_val:
                df_normalized[col] = ((max_val - df_normalized[col]) / (max_val - min_val)) * 100
            else:
                df_normalized[col] = 50  # Default to middle value if no variation
        else:
            # For positive indicators: normalize as (value - min) / (max - min) * 100
            min_val = df_normalized[col].min()
            max_val = df_normalized[col].max()
            if max_val > min_val:
                df_normalized[col] = ((df_normalized[col] - min_val) / (max_val - min_val)) * 100
            else:
                df_normalized[col] = 50  # Default to middle value if no variation
        
        # Cap all normalized values at 95% to avoid 100%
        df_normalized[col] = df_normalized[col].apply(lambda x: min(x, 95.0))
    
    return df_normalized

df, kpi_df, kpi_original_df, validation_df, convergence_df = load_data()

# Normalize KPI values for display
kpi_original_normalized = normalize_kpi_values(kpi_original_df)

# Separate historical and forecast data
historical_df = df[df["Year"] <= 2024]
forecast_df = df[df["Year"] > 2024]
combined_df = df.copy()

# ============= ENHANCED HEADER =============
st.markdown("""
<div class="main-header">
    <h1>Forecast-Driven Inclusion Index 2030</h1>
    <h3 style="margin: 1rem 0; font-weight: 300;">India's Financial Inclusion Trajectory: Past, Present & Future</h3>
    <p style="font-size: 0.95em; opacity: 0.95;">
        <strong>2018-2024 Historical Analysis</strong> | <strong>2025-2030 ML Forecasts</strong> | 
        <strong>28 States Tracked</strong> | <strong>15+ KPI Indicators</strong>
    </p>
</div>
""", unsafe_allow_html=True)

# ============= SIDEBAR NAVIGATION =============
st.sidebar.markdown("## 🎯 NAVIGATION MENU")
page = st.sidebar.radio("Select View", [
    "🗺️ INTERACTIVE MAP EXPLORER",
    "📊 NATIONAL DASHBOARD", 
    "🏆 STATE RANKINGS",
    "🔍 STATE DEEP DIVE",
    "🔮 FORECAST ANALYSIS",
    "⚖️ COMPARATIVE INSIGHTS",
    "🌍 MACRO TRENDS",
    "💬 AI CHATBOT"
], label_visibility="collapsed")

# ============= SIDEBAR FILTERS =============
st.sidebar.markdown("---")
st.sidebar.markdown("## 🔍 FILTERS & OPTIONS")

selected_state = st.sidebar.selectbox(
    "📍 Select Your State:",
    sorted(df["State"].unique()),
    key="state_select"
)

show_advanced = st.sidebar.checkbox("📈 Show Advanced Metrics", value=False)

st.sidebar.markdown("---")
st.sidebar.markdown("## 📊 QUICK STATS")
latest_year = df["Year"].max()
latest_data = df[df["Year"] == latest_year]
national_avg = latest_data["Inclusion_Index"].mean()

col1, col2 = st.sidebar.columns(2)
with col1:
    st.metric("🏆 National Avg", f"{national_avg:.1f}")
with col2:
    top_state_name = latest_data.nlargest(1, "Inclusion_Index")["State"].values[0]
    st.metric("🥇 Top", top_state_name[:10])

# ============= FILTER DATA =============
state_data = combined_df[combined_df["State"] == selected_state].sort_values("Year")
state_historical = historical_df[historical_df["State"] == selected_state].sort_values("Year")
state_forecast = forecast_df[forecast_df["State"] == selected_state].sort_values("Year")
kpi_state = kpi_df[kpi_df["State"] == selected_state]

# ========== PAGE 0: INTERACTIVE MAP EXPLORER ==========
if page == "🗺️ INTERACTIVE MAP EXPLORER":

    st.markdown('<div class="tab-content">', unsafe_allow_html=True)
    st.markdown("### 🗺️ India Financial Inclusion Map")
    st.markdown("**Green bubbles = High scores | Red bubbles = Low scores | Hover to see exact values**")

    # Get latest year data
    latest_year = combined_df["Year"].max()
    map_data = combined_df[combined_df["Year"] == latest_year].copy()
    
    # State center coordinates for India
    state_centers = {
        'Andhra Pradesh': {'lat': 15.91, 'lon': 79.74},
        'Arunachal Pradesh': {'lat': 28.22, 'lon': 94.72},
        'Assam': {'lat': 26.20, 'lon': 92.94},
        'Bihar': {'lat': 25.10, 'lon': 85.31},
        'Chhattisgarh': {'lat': 21.28, 'lon': 81.87},
        'Goa': {'lat': 15.30, 'lon': 74.12},
        'Gujarat': {'lat': 22.26, 'lon': 71.19},
        'Haryana': {'lat': 29.06, 'lon': 76.09},
        'Himachal Pradesh': {'lat': 31.10, 'lon': 77.17},
        'Jharkhand': {'lat': 23.61, 'lon': 85.28},
        'Karnataka': {'lat': 15.32, 'lon': 75.71},
        'Kerala': {'lat': 10.85, 'lon': 76.27},
        'Madhya Pradesh': {'lat': 22.97, 'lon': 78.66},
        'Maharashtra': {'lat': 19.76, 'lon': 75.71},
        'Manipur': {'lat': 24.66, 'lon': 93.81},
        'Meghalaya': {'lat': 25.59, 'lon': 91.10},
        'Mizoram': {'lat': 23.27, 'lon': 93.30},
        'Nagaland': {'lat': 26.34, 'lon': 94.48},
        'Odisha': {'lat': 20.15, 'lon': 84.87},
        'Punjab': {'lat': 31.15, 'lon': 75.34},
        'Rajasthan': {'lat': 27.02, 'lon': 74.22},
        'Sikkim': {'lat': 27.53, 'lon': 88.51},
        'Tamil Nadu': {'lat': 11.13, 'lon': 78.66},
        'Telangana': {'lat': 18.11, 'lon': 79.02},
        'Tripura': {'lat': 23.94, 'lon': 91.99},
        'Uttar Pradesh': {'lat': 26.85, 'lon': 80.95},
        'Uttarakhand': {'lat': 30.07, 'lon': 79.02},
        'West Bengal': {'lat': 22.99, 'lon': 87.85}
    }
    
    # Add coordinates to map data
    lats, lons, texts, scores, names = [], [], [], [], []
    for _, row in map_data.iterrows():
        state = row['State']
        if state in state_centers:
            score = row['Inclusion_Index']
            lats.append(state_centers[state]['lat'])
            lons.append(state_centers[state]['lon'])
            scores.append(score)
            names.append(state)
            texts.append(f"{score:.1f}")
    
    # State boundary polygons for India (outlines)
    state_boundaries_geo = [
        {'name': 'Andhra Pradesh', 'lat': [12.97, 12.97, 19.07, 19.07, 12.97], 'lon': [76.81, 84.64, 84.64, 76.81, 76.81]},
        {'name': 'Arunachal Pradesh', 'lat': [26.68, 26.68, 29.38, 29.38, 26.68], 'lon': [91.69, 97.37, 97.37, 91.69, 91.69]},
        {'name': 'Assam', 'lat': [24.17, 24.17, 27.78, 27.78, 24.17], 'lon': [89.74, 96.01, 96.01, 89.74, 89.74]},
        {'name': 'Bihar', 'lat': [24.20, 24.20, 27.31, 27.31, 24.20], 'lon': [83.03, 88.17, 88.17, 83.03, 83.03]},
        {'name': 'Chhattisgarh', 'lat': [17.78, 17.78, 24.07, 24.07, 17.78], 'lon': [80.27, 84.19, 84.19, 80.27, 80.27]},
        {'name': 'Goa', 'lat': [14.75, 14.75, 16.00, 16.00, 14.75], 'lon': [73.59, 74.33, 74.33, 73.59, 73.59]},
        {'name': 'Gujarat', 'lat': [20.12, 20.12, 24.71, 24.71, 20.12], 'lon': [68.03, 74.48, 74.48, 68.03, 68.03]},
        {'name': 'Haryana', 'lat': [27.39, 27.39, 30.96, 30.96, 27.39], 'lon': [74.46, 77.59, 77.59, 74.46, 74.46]},
        {'name': 'Himachal Pradesh', 'lat': [30.38, 30.38, 33.25, 33.25, 30.38], 'lon': [75.72, 79.04, 79.04, 75.72, 75.72]},
        {'name': 'Jharkhand', 'lat': [21.99, 21.99, 25.31, 25.31, 21.99], 'lon': [83.30, 87.94, 87.94, 83.30, 83.30]},
        {'name': 'Karnataka', 'lat': [11.59, 11.59, 18.45, 18.45, 11.59], 'lon': [74.05, 78.59, 78.59, 74.05, 74.05]},
        {'name': 'Kerala', 'lat': [8.18, 8.18, 12.79, 12.79, 8.18], 'lon': [74.86, 77.41, 77.41, 74.86, 74.86]},
        {'name': 'Madhya Pradesh', 'lat': [21.06, 21.06, 26.87, 26.87, 21.06], 'lon': [74.02, 82.80, 82.80, 74.02, 74.02]},
        {'name': 'Maharashtra', 'lat': [15.60, 15.60, 22.02, 22.02, 15.60], 'lon': [72.77, 80.94, 80.94, 72.77, 72.77]},
        {'name': 'Manipur', 'lat': [23.83, 23.83, 25.68, 25.68, 23.83], 'lon': [92.83, 94.78, 94.78, 92.83, 92.83]},
        {'name': 'Meghalaya', 'lat': [25.06, 25.06, 26.11, 26.11, 25.06], 'lon': [89.52, 92.68, 92.68, 89.52, 89.52]},
        {'name': 'Mizoram', 'lat': [21.91, 21.91, 24.64, 24.64, 21.91], 'lon': [92.15, 93.45, 93.45, 92.15, 92.15]},
        {'name': 'Nagaland', 'lat': [25.61, 25.61, 27.06, 27.06, 25.61], 'lon': [93.33, 95.63, 95.63, 93.33, 93.33]},
        {'name': 'Odisha', 'lat': [17.78, 17.78, 22.14, 22.14, 17.78], 'lon': [81.37, 87.61, 87.61, 81.37, 81.37]},
        {'name': 'Punjab', 'lat': [29.96, 29.96, 32.51, 32.51, 29.96], 'lon': [73.89, 76.94, 76.94, 73.89, 73.89]},
        {'name': 'Rajasthan', 'lat': [23.03, 23.03, 30.20, 30.20, 23.03], 'lon': [69.48, 78.17, 78.17, 69.48, 69.48]},
        {'name': 'Sikkim', 'lat': [27.06, 27.06, 28.13, 28.13, 27.06], 'lon': [88.01, 88.81, 88.81, 88.01, 88.01]},
        {'name': 'Tamil Nadu', 'lat': [8.07, 8.07, 13.49, 13.49, 8.07], 'lon': [76.19, 80.36, 80.36, 76.19, 76.19]},
        {'name': 'Telangana', 'lat': [15.91, 15.91, 19.91, 19.91, 15.91], 'lon': [77.03, 81.46, 81.46, 77.03, 77.03]},
        {'name': 'Tripura', 'lat': [22.93, 22.93, 24.51, 24.51, 22.93], 'lon': [91.15, 92.33, 92.33, 91.15, 91.15]},
        {'name': 'Uttar Pradesh', 'lat': [23.87, 23.87, 31.28, 31.28, 23.87], 'lon': [77.08, 84.63, 84.63, 77.08, 77.08]},
        {'name': 'Uttarakhand', 'lat': [28.72, 28.72, 31.45, 31.45, 28.72], 'lon': [77.56, 80.22, 80.22, 77.56, 77.56]},
        {'name': 'West Bengal', 'lat': [21.54, 21.54, 27.33, 27.33, 21.54], 'lon': [85.83, 89.09, 89.09, 85.83, 85.83]}
    ]
    
    # Create map with score bubbles on clean India map
    fig_map = go.Figure()
    
    # Add score bubbles on top of map
    fig_map.add_trace(go.Scattergeo(
        lon=lons,
        lat=lats,
        mode='markers+text',
        marker=dict(
            size=[16 + (s/100)*18 for s in scores],
            color=scores,
            colorscale='RdYlGn',
            showscale=True,
            colorbar=dict(
                title="Score",
                thickness=20,
                len=0.65,
                x=1.00,
                tickfont=dict(size=11)
            ),
            line=dict(width=2.5, color='white'),
            opacity=0.88
        ),
        text=texts,
        textposition='middle center',
        textfont=dict(color='white', size=10, family='Arial Black'),
        customdata=list(zip(names, scores)),
        hovertemplate='<b>%{customdata[0]}</b><br>Score: %{customdata[1]:.2f}<extra></extra>',
        name=''
    ))
    
    fig_map.update_layout(
        geo=dict(
            scope='asia',
            center=dict(lat=20.5937, lon=78.9629),
            projection_type='natural earth',
            lonaxis_range=[68, 98],
            lataxis_range=[8, 35],
            showland=True,
            landcolor='white',
            coastlinewidth=2,
            coastlinecolor='rgb(0, 0, 0)',
            countrywidth=2,
            countrycolor='rgb(50, 50, 50)',
            showlakes=False,
            showocean=False,
            bgcolor='white',
            resolution=50,
            showcountries=True,
            showsubunits=True,
            subunitcolor='rgb(100, 100, 100)',
            subunitwidth=1.5
        ),
        height=720,
        width=None,
        margin=dict(r=0, t=100, l=0, b=0),
        title=dict(
            text=f'<b>🗺️ Financial Inclusion Index - India {latest_year}</b><br><sub>All 28 States with Performance Scores</sub>',
            x=0.5,
            xanchor='center',
            font=dict(color='#333', size=20)
        ),
        paper_bgcolor='white',
        font=dict(color='#333', size=12),
        hovermode='closest',
        showlegend=False
    )
    
    st.plotly_chart(fig_map, use_container_width=True)

    # State selector and info
    st.markdown("---")
    col1, col2, col3 = st.columns([2, 1, 1])
    
    with col1:
        selected_map_state = st.selectbox(
            "📍 Select a state to explore details:",
            [""] + sorted(names),
            key="map_select_final"
        )
    
    
    if selected_map_state and selected_map_state != "":
        st.session_state.selected_state = selected_map_state
        # Find score for selected state
        idx = names.index(selected_map_state)
        state_score = scores[idx]
        with col2:
            st.metric("Score", f"{state_score:.2f}")
        with col3:
            # Calculate rank
            sorted_indices = sorted(range(len(scores)), key=lambda i: scores[i], reverse=True)
            rank_pos = sorted_indices.index(idx) + 1
            st.metric("Rank", f"{rank_pos}/28")

    # Display state information when selected
    if selected_map_state and selected_map_state != "":
        state_info = STATE_FUNDAMENTALS.get(selected_map_state, {})
        state_data = map_data[map_data["State"] == selected_map_state]
        current_score = state_data['Inclusion_Index'].values[0] if len(state_data) > 0 else 0
        # Get historical data for charts
        state_map_data = combined_df[combined_df["State"] == selected_map_state].copy()

        # State header
        st.markdown(f"""
        <div class="state-info-card">
            <h2 style="margin: 0; position: relative; z-index: 2;">📍 {selected_map_state}</h2>
            <h4 style="margin: 0.5rem 0; position: relative; z-index: 2;">Capital: {state_info.get('capital', 'N/A')}</h4>
            <div style="display: grid; grid-template-columns: 1fr 1fr; gap: 20px; margin-top: 15px; position: relative; z-index: 2;">
                <div>
                    <p style="margin: 0; font-size: 0.9em; opacity: 0.9;">Population: {state_info.get('population', 'N/A')}</p>
                    <p style="margin: 0.5rem 0 0 0; font-size: 0.9em; opacity: 0.9;">Area: {state_info.get('area', 'N/A')}</p>
                </div>
                <div>
                    <p style="margin: 0; font-size: 0.9em; opacity: 0.9;">Literacy: {state_info.get('literacy_rate', 'N/A')}</p>
                    <p style="margin: 0.5rem 0 0 0; font-size: 0.9em; opacity: 0.9;">GDP Contribution: {state_info.get('gdp_contribution', 'N/A')}</p>
                </div>
            </div>
        </div>
        """, unsafe_allow_html=True)

        # Fundamentals
        if state_info:
            st.markdown(f"""
            <div class="fundamental-card">
                <h3 style="margin: 0 0 1rem 0;">🏛️ State Fundamentals</h3>
                <p style="margin: 0.5rem 0;"><strong>🏴 Foundation:</strong> {state_info.get('foundation', 'N/A')}</p>
                <p style="margin: 0.5rem 0;"><strong>🎯 Key Sectors:</strong> {', '.join(state_info.get('key_sectors', []))}</p>
                <p style="margin: 0.5rem 0;"><strong>💪 Strengths:</strong> {', '.join(state_info.get('strengths', []))}</p>
                <p style="margin: 0.5rem 0;"><strong>🏙️ Major Cities:</strong> {', '.join(state_info.get('key_cities', [])[:3])}</p>
                <p style="margin: 0.5rem 0;"><strong>🎭 Cultural Heritage:</strong> {state_info.get('cultural_heritage', 'N/A')}</p>
            </div>
            """, unsafe_allow_html=True)

        # KPI Showcase
        st.markdown("### 📊 Financial Inclusion Profile")

        col1, col2, col3 = st.columns(3)

        with col1:
            st.markdown(f"""
            <div class="kpi-box">
                <h3>{current_score:.1f}</h3>
                <p>2024 Index Score</p>
            </div>
            """, unsafe_allow_html=True)

        with col2:
            # Calculate rank for this state
            all_scores = map_data.sort_values('Inclusion_Index', ascending=False).reset_index(drop=True)
            state_rank = all_scores[all_scores['State'] == selected_map_state].index[0] + 1
            st.markdown(f"""
            <div class="kpi-box" style="background: linear-gradient(135deg, #f093fb 0%, #f5576c 100%);">
                <h3>#{state_rank}/{len(all_scores)}</h3>
                <p>National Ranking</p>
            </div>
            """, unsafe_allow_html=True)

        with col3:
            if not state_historical.empty:
                start = state_historical.iloc[0]["Inclusion_Index"]
                end = state_historical.iloc[-1]["Inclusion_Index"]
                growth = ((end - start) / start * 100) if start != 0 else 0
                st.markdown(f"""
                <div class="kpi-box" style="background: linear-gradient(135deg, #4facfe 0%, #00f2fe 100%);">
                    <h3>{growth:+.1f}%</h3>
                    <p>Growth (2018-2024)</p>
                </div>
                """, unsafe_allow_html=True)

        # Charts
        col1, col2 = st.columns(2)

        with col1:
            fig_trend = px.line(
                state_map_data,
                x="Year",
                y="Inclusion_Index",
                markers=True,
                title=f"<b>{selected_map_state} - Inclusion Trend (2018-2030)</b>",
                color_discrete_sequence=['#667eea']
            )
            fig_trend.update_traces(line=dict(width=3), marker=dict(size=8))
            fig_trend.update_layout(height=350, hovermode='x unified')
            st.plotly_chart(fig_trend, use_container_width=True)

        with col2:
            hist_data = state_map_data[state_map_data["Year"] <= 2024]
            forecast_data_map = state_map_data[state_map_data["Year"] > 2024]

            fig_combined = go.Figure()

            if not hist_data.empty:
                fig_combined.add_trace(go.Scatter(
                    x=hist_data["Year"],
                    y=hist_data["Inclusion_Index"],
                    mode='lines+markers',
                    name='Historical',
                    line=dict(color='#667eea', width=3),
                    marker=dict(size=8),
                    fill='tozeroy',
                    fillcolor='rgba(102, 126, 234, 0.2)'
                ))

            if not forecast_data_map.empty:
                fig_combined.add_trace(go.Scatter(
                    x=forecast_data_map["Year"],
                    y=forecast_data_map["Inclusion_Index"],
                    mode='lines+markers',
                    name='Forecast',
                    line=dict(color='#f5576c', width=3, dash='dash'),
                    marker=dict(size=8),
                    fill='tozeroy',
                    fillcolor='rgba(245, 87, 108, 0.2)'
                ))

            fig_combined.update_layout(
                title=f"<b>Historical vs Forecast - {selected_map_state}</b>",
                height=350,
                showlegend=True,
                hovermode='x unified'
            )
            st.plotly_chart(fig_combined, use_container_width=True)

    st.markdown('</div>', unsafe_allow_html=True)

# ========== PAGE 1: STATE RANKINGS ==========
elif page == "🏆 STATE RANKINGS":

    st.markdown('<div class="tab-content">', unsafe_allow_html=True)
    st.markdown("### 🏆 State Rankings 2030 - Forecast-Driven Performance")
    st.markdown("**Complete ranking of all 28 states by predicted Inclusion Index scores for 2030**")

    # Get 2030 forecast data
    forecast_2030 = df[df["Year"] == 2030].sort_values("Inclusion_Index", ascending=False).reset_index(drop=True)
    forecast_2030["Rank"] = range(1, len(forecast_2030) + 1)

    # Merge with convergence data
    ranking_df = forecast_2030.merge(convergence_df, on="State", how="left")

    # Add validation data
    ranking_df = ranking_df.merge(validation_df, on="State", how="left")

    # Create ranking table
    st.markdown("#### 📊 2030 Inclusion Index Rankings")

    # Summary stats
    col1, col2, col3, col4 = st.columns(4)
    with col1:
        st.metric("🥇 Top Performer", f"{ranking_df.iloc[0]['State']}", f"{ranking_df.iloc[0]['Inclusion_Index']:.1f}")
    with col2:
        st.metric("🥈 Runner-up", f"{ranking_df.iloc[1]['State']}", f"{ranking_df.iloc[1]['Inclusion_Index']:.1f}")
    with col3:
        st.metric("🥉 Third Place", f"{ranking_df.iloc[2]['State']}", f"{ranking_df.iloc[2]['Inclusion_Index']:.1f}")
    with col4:
        avg_score = ranking_df["Inclusion_Index"].mean()
        st.metric("📈 National Average", f"{avg_score:.1f}")

    # Main ranking table
    st.markdown("#### 🏅 Complete Rankings Table")

    # Color coding function
    def get_performance_color(score):
        if score >= 85: return "#10B981"  # Green
        elif score >= 70: return "#F59E0B"  # Yellow/Orange
        elif score >= 55: return "#F97316"  # Orange
        else: return "#EF4444"  # Red

    def get_trend_icon(trend):
        return "📈" if trend == "Converging" else "📉"

    # Display table
    table_data = []
    for _, row in ranking_df.iterrows():
        table_data.append({
            "Rank": f"#{row['Rank']}",
            "State": row["State"],
            "2030 Score": f"{row['Inclusion_Index']:.2f}",
            "Trend": f"{get_trend_icon(row['Trend'])} {row['Trend']}",
            "MAPE": f"{row['MAPE']:.2f}%" if pd.notna(row['MAPE']) else "N/A",
            "Historical Change": f"{row['Historical_Change']:+.2f}"
        })

    ranking_table = pd.DataFrame(table_data)

    # Style the table
    def style_ranking_table(df):
        return df.style.apply(lambda x: [
            'background-color: #1E3A8A; color: white; font-weight: bold' if x.name == 0 else
            'background-color: #3B82F6; color: white; font-weight: bold' if x.name == 1 else
            'background-color: #06B6D4; color: white; font-weight: bold' if x.name == 2 else
            'background-color: #1E293B; color: #F1F5F9' for _ in x
        ], axis=1).set_properties(**{
            'text-align': 'center',
            'padding': '10px',
            'border': '1px solid #374151'
        })

    st.dataframe(ranking_table, use_container_width=True, hide_index=True)

    # Forecast Validation Section
    st.markdown("---")
    st.markdown("#### 🔍 Forecast Accuracy Validation")
    st.markdown("**Model Performance Metrics (ARIMA 1,1,1)**")

    val_col1, val_col2, val_col3 = st.columns(3)
    with val_col1:
        avg_mape = validation_df["MAPE"].mean()
        st.metric("📊 Average MAPE", f"{avg_mape:.2f}%", 
                 "Excellent" if avg_mape < 5 else "Good" if avg_mape < 10 else "Needs Review")
    with val_col2:
        min_mape = validation_df["MAPE"].min()
        best_state = validation_df.loc[validation_df["MAPE"].idxmin(), "State"]
        st.metric("🎯 Best Forecast", f"{best_state[:12]}", f"{min_mape:.2f}%")
    with val_col3:
        max_mape = validation_df["MAPE"].max()
        worst_state = validation_df.loc[validation_df["MAPE"].idxmax(), "State"]
        st.metric("⚠️ Needs Attention", f"{worst_state[:12]}", f"{max_mape:.2f}%")

    # Convergence Analysis
    st.markdown("---")
    st.markdown("#### 📈 Convergence vs Divergence Analysis")
    st.markdown("**Trend analysis based on historical data (2018-2023)**")

    conv_col1, conv_col2 = st.columns(2)
    with conv_col1:
        converging_count = len(convergence_df[convergence_df["Trend"] == "Converging"])
        st.metric("📈 Converging States", f"{converging_count}/28", 
                 f"{(converging_count/28*100):.0f}% of states")
    with conv_col2:
        avg_slope = convergence_df["Trend_Slope"].mean()
        st.metric("📊 Average Trend", f"{avg_slope:+.2f} pts/year", 
                 "Strong upward" if avg_slope > 2 else "Moderate upward")

    # Trend distribution
    trend_counts = convergence_df["Trend_Description"].value_counts()
    st.markdown("##### Trend Distribution")
    for trend, count in trend_counts.items():
        st.markdown(f"**{trend}**: {count} states")

    st.markdown('</div>', unsafe_allow_html=True)

# ========== PAGE 2: NATIONAL DASHBOARD ==========
elif page == "📊 NATIONAL DASHBOARD":

    st.markdown('<div class="tab-content">', unsafe_allow_html=True)

    latest_year = combined_df["Year"].max()
    latest_data = combined_df[combined_df["Year"] == latest_year].sort_values("Inclusion_Index", ascending=False)

    # MEGA STATS
    st.markdown("### 📈 2024 NATIONAL SNAPSHOT")

    col1, col2, col3, col4, col5 = st.columns(5)

    with col1:
        avg = latest_data["Inclusion_Index"].mean()
        st.markdown(f"""<div class="stat-item"><h4>🏆 National Avg</h4><p>{avg:.1f}</p></div>""", unsafe_allow_html=True)

    with col2:
        top = latest_data.iloc[0]
        st.markdown(f"""<div class="stat-item" style="background: linear-gradient(135deg, #00d2d3 0%, #00ffa3 100%);"><h4>🥇 Top State</h4><p>{top['State'][:12]}</p></div>""", unsafe_allow_html=True)

    with col3:
        top_score = top["Inclusion_Index"]
        st.markdown(f"""<div class="stat-item" style="background: linear-gradient(135deg, #fa709a 0%, #fee140 100%);"><h4>🎯 Top Score</h4><p>{top_score:.1f}</p></div>""", unsafe_allow_html=True)

    with col4:
        bottom = latest_data.iloc[-1]
        st.markdown(f"""<div class="stat-item" style="background: linear-gradient(135deg, #4facfe 0%, #00f2fe 100%);"><h4>📍 Emerging</h4><p>{bottom['State'][:12]}</p></div>""", unsafe_allow_html=True)

    with col5:
        range_val = top_score - bottom["Inclusion_Index"]
        st.markdown(f"""<div class="stat-item" style="background: linear-gradient(135deg, #f093fb 0%, #f5576c 100%);"><h4>📊 Spread</h4><p>{range_val:.1f}</p></div>""", unsafe_allow_html=True)

    st.markdown("---")

    # RANKINGS
    col1, col2 = st.columns(2)

    with col1:
        st.markdown("### 🏆 TOP 15 PERFORMERS")
        top_15 = latest_data.head(15).reset_index(drop=True)
        top_15["Rank"] = range(1, 16)

        fig_top = px.bar(
            top_15,
            x="Inclusion_Index",
            y="State",
            orientation='h',
            color="Inclusion_Index",
            color_continuous_scale="Viridis",
            title="<b>Top 15 States by Inclusion Index</b>",
            labels={"Inclusion_Index": "Score"},
            height=450
        )
        fig_top.update_layout(showlegend=False, xaxis_title="Score", yaxis_title="")
        st.plotly_chart(fig_top, use_container_width=True)

    with col2:
        st.markdown("### 📊 PERFORMANCE DISTRIBUTION")
        
        fig_dist = go.Figure(data=[
            go.Histogram(
                x=latest_data["Inclusion_Index"],
                nbinsx=12,
                marker=dict(
                    color=latest_data["Inclusion_Index"],
                    colorscale='Viridis',
                    line=dict(color='white', width=2)
                )
            )
        ])
        
        fig_dist.add_vline(
            x=avg,
            line_dash="dash",
            line_color="red",
            annotation_text=f"Avg: {avg:.1f}",
            annotation_position="top right"
        )
        
        fig_dist.update_layout(
            title="<b>State Performance Distribution</b>",
            xaxis_title="Inclusion Index Score",
            yaxis_title="Number of States",
            height=450,
            showlegend=False,
            hovermode='x unified'
        )
        st.plotly_chart(fig_dist, use_container_width=True)

    st.markdown('</div>', unsafe_allow_html=True)

# ========== PAGE 3: STATE DEEP DIVE ==========
elif page == "🔍 STATE DEEP DIVE":

    st.markdown('<div class="tab-content">', unsafe_allow_html=True)

    state_info = STATE_FUNDAMENTALS.get(selected_state, {})

    # State header
    st.markdown(f"""
    <div class="state-info-card">
        <h1 style="margin: 0; position: relative; z-index: 2;">📍 {selected_state}</h1>
        <h3 style="margin: 0.5rem 0; position: relative; z-index: 2; font-weight: 300;">Comprehensive State Profile</h3>
    </div>
    """, unsafe_allow_html=True)

    # State Fundamentals
    if state_info:
        st.markdown(f"""
        <div class="fundamental-card">
            <h2 style="margin: 0 0 1.5rem 0;">🏛️ State Fundamentals</h2>
            <div style="display: grid; grid-template-columns: 1fr 1fr; gap: 2rem;">
                <div>
                    <h4 style="color: rgba(255,255,255,0.9);">📜 Foundation</h4>
                    <p>{state_info.get('foundation', 'N/A')}</p>
                    <h4 style="color: rgba(255,255,255,0.9); margin-top: 1.5rem;">🎯 Key Sectors</h4>
                    <p>{', '.join(state_info.get('key_sectors', []))}</p>
                </div>
                <div>
                    <h4 style="color: rgba(255,255,255,0.9);">💪 Strengths</h4>
                    <p>{', '.join(state_info.get('strengths', []))}</p>
                    <h4 style="color: rgba(255,255,255,0.9); margin-top: 1.5rem;">🏙️ Key Cities</h4>
                    <p>{', '.join(state_info.get('key_cities', []))}</p>
                </div>
            </div>
            <h4 style="color: rgba(255,255,255,0.9); margin-top: 1.5rem;">🎭 Cultural Heritage</h4>
            <p>{state_info.get('cultural_heritage', 'N/A')}</p>
        </div>
        """, unsafe_allow_html=True)
        
        # Add Challenges Section
        st.markdown("### ⚠️ CHALLENGES & OPPORTUNITIES")
        col1, col2 = st.columns(2)
        
        with col1:
            st.markdown(f"""
            <div class="forecast-card">
                <h4 style="margin: 0 0 1rem 0;">🔴 Key Challenges</h4>
                <ul style="padding-left: 20px; color: #E0E0E0;">
                    {''.join([f'<li style="margin: 0.5rem 0;">{challenge}</li>' for challenge in state_info.get('challenges', [])])}
                </ul>
            </div>
            """, unsafe_allow_html=True)
        
        with col2:
            st.markdown(f"""
            <div class="state-info-card">
                <h4 style="margin: 0 0 1rem 0;">📊 Key Demographics</h4>
                <div style="font-size: 0.95em; color: #E0E0E0;">
                    <p><strong>Population:</strong> {state_info.get('population', 'N/A')}</p>
                    <p><strong>Area:</strong> {state_info.get('area', 'N/A')}</p>
                    <p><strong>Literacy Rate:</strong> {state_info.get('literacy_rate', 'N/A')}</p>
                    <p><strong>GDP Contribution:</strong> {state_info.get('gdp_contribution', 'N/A')}</p>
                </div>
            </div>
            """, unsafe_allow_html=True)

    # KPI & KPA Analysis
    st.markdown("### 📊 KPI & KPA PERFORMANCE ANALYSIS")

    # Use normalized data for KPI display (all values 0-100%)
    kpi_normalized_state = kpi_original_normalized[kpi_original_normalized["State"] == selected_state]
    
    if not kpi_normalized_state.empty:
        try:
            # Get the latest year available in the data
            latest_year_kpi = kpi_normalized_state["Year"].max()
            latest_kpi_normalized = kpi_normalized_state[kpi_normalized_state["Year"] == latest_year_kpi].iloc[-1]
            
            # Exclude non-numeric columns and State/Year
            exclude_cols = ["State", "Year"]
            kpi_cols = [col for col in latest_kpi_normalized.index if col not in exclude_cols]

            if len(kpi_cols) > 0:
                # Filter numeric columns only
                numeric_cols = [col for col in kpi_cols if pd.api.types.is_numeric_dtype(latest_kpi_normalized[col])]
                
                if len(numeric_cols) > 0:
                    kpi_data = latest_kpi_normalized[numeric_cols].sort_values(ascending=False)

                    col1, col2 = st.columns([3, 1])

                    with col1:
                        # Create enhanced bar chart with normalized values (0-100%)
                        fig_kpi = go.Figure()
                        fig_kpi.add_trace(go.Bar(
                            y=kpi_data.index,
                            x=kpi_data.values,
                            orientation='h',
                            marker=dict(
                                color=kpi_data.values,
                                colorscale='Viridis',
                                cmin=0,
                                cmax=100,
                                showscale=True,
                                colorbar=dict(title="Score (%)")
                            ),
                            text=[f"{val:.1f}%" for val in kpi_data.values],
                            textposition='outside'
                        ))
                        fig_kpi.update_layout(
                            title=f"<b>{selected_state} - KPI Performance Breakdown (2024)</b>",
                            xaxis_title="Normalized Score (0-100%)",
                            yaxis_title="KPI Indicator",
                            xaxis=dict(range=[0, 110]),
                            height=500,
                            showlegend=False,
                            template='plotly_dark'
                        )
                        st.plotly_chart(fig_kpi, use_container_width=True)

                    with col2:
                        strengths = kpi_data.head(3)
                        weaknesses = kpi_data.tail(3)

                        st.markdown("### 💪 TOP 3 STRENGTHS")
                        for idx, (kpi, val) in enumerate(strengths.items(), 1):
                            st.markdown(f"""
                            <div style="background: linear-gradient(135deg, #00F5A0 0%, #00C853 100%);
                                       color: #0A0E27; padding: 12px; border-radius: 10px; margin: 8px 0;
                                       border-left: 4px solid #00F5A0; font-weight: 600;">
                                <strong>{idx}. {kpi[:30]}</strong><br>
                                <span style="font-weight: bold; font-size: 1.1em;">{val:.1f}%</span>
                            </div>
                            """, unsafe_allow_html=True)

                        st.markdown("### ⚠️ FOCUS AREAS")
                        for idx, (kpi, val) in enumerate(weaknesses.items(), 1):
                            st.markdown(f"""
                            <div style="background: linear-gradient(135deg, #FF6B6B 0%, #E63946 100%);
                                       color: #FFF; padding: 12px; border-radius: 10px; margin: 8px 0;
                                       border-left: 4px solid #FF6B6B; font-weight: 600;">
                                <strong>{idx}. {kpi[:30]}</strong><br>
                                <span style="font-weight: bold; font-size: 1.1em;">{val:.1f}%</span>
                            </div>
                            """, unsafe_allow_html=True)
                else:
                    st.warning("⚠️ No numeric KPI data available for this state")
            else:
                st.info("ℹ️ KPI data currently unavailable for comparison")
        except Exception as e:
            st.error(f"Error loading KPI analysis: {str(e)}")
            st.info("📊 KPI analysis will be available when data is fully processed")
    
    # Comparative Analysis Section
    st.markdown("---")
    st.markdown("### 📈 STATE RANKING & COMPARATIVE ANALYSIS")
    
    latest_year = combined_df["Year"].max()
    latest_rankings = latest_data.sort_values("Inclusion_Index", ascending=False).reset_index(drop=True)
    latest_rankings['Rank'] = range(1, len(latest_rankings) + 1)
    
    # Find current state rank
    current_rank = latest_rankings[latest_rankings['State'] == selected_state]['Rank'].values
    if len(current_rank) > 0:
        rank_position = int(current_rank[0])
        rank_out_of = len(latest_rankings)
        
        col1, col2, col3 = st.columns(3)
        with col1:
            st.markdown(f"""
            <div class="stat-item">
                <h4>National Rank</h4>
                <p style="font-size: 2.5em; margin: 0.5rem 0;">{rank_position}/{rank_out_of}</p>
                <p style="font-size: 0.9em; margin: 0;">Percentile: {(rank_position/rank_out_of)*100:.1f}%</p>
            </div>
            """, unsafe_allow_html=True)
        
        with col2:
            state_score = latest_data[latest_data['State'] == selected_state]['Inclusion_Index'].values[0]
            national_avg = latest_data['Inclusion_Index'].mean()
            diff = state_score - national_avg
            st.markdown(f"""
            <div class="stat-item">
                <h4>vs National Avg</h4>
                <p style="font-size: 2.5em; margin: 0.5rem 0;">{diff:+.2f}</p>
                <p style="font-size: 0.9em; margin: 0;">State: {state_score:.2f} | Avg: {national_avg:.2f}</p>
            </div>
            """, unsafe_allow_html=True)
        
        with col3:
            top_state = latest_rankings.iloc[0]
            gap_to_top = top_state['Inclusion_Index'] - state_score
            st.markdown(f"""
            <div class="stat-item">
                <h4>Gap to Top State</h4>
                <p style="font-size: 2.5em; margin: 0.5rem 0;">{gap_to_top:.2f}</p>
                <p style="font-size: 0.9em; margin: 0;">Top: {top_state['State']}</p>
            </div>
            """, unsafe_allow_html=True)
    
    # Top 10 states comparison
    st.markdown("#### 🏆 Top 10 States (2024)")
    top_10 = latest_rankings.head(10)[['Rank', 'State', 'Inclusion_Index']].copy()
    top_10['Inclusion_Index'] = top_10['Inclusion_Index'].round(2)
    st.dataframe(top_10.set_index('Rank'), use_container_width=True)

    st.markdown('</div>', unsafe_allow_html=True)

# ========== PAGE 4: FORECAST ANALYSIS ==========
elif page == "🔮 FORECAST ANALYSIS":

    st.markdown('<div class="tab-content">', unsafe_allow_html=True)
    st.markdown(f"### 🔮 {selected_state} - Forecast through 2030")
    st.info("🤖 **ARIMA(1,1,1) ML Model** | Trained on 2018-2024 historical data | 6-year forward projection")

    if not state_forecast.empty:
        col1, col2 = st.columns([2, 1])

        with col1:
            # Forecast chart
            fig_forecast = go.Figure()

            # Add historical context
            if not state_historical.empty:
                fig_forecast.add_trace(go.Scatter(
                    x=state_historical["Year"],
                    y=state_historical["Inclusion_Index"],
                    mode='lines+markers',
                    name='Historical (2018-2024)',
                    line=dict(color='#667eea', width=3),
                    marker=dict(size=8),
                    fill='tozeroy',
                    fillcolor='rgba(102, 126, 234, 0.15)'
                ))

            fig_forecast.add_trace(go.Scatter(
                x=state_forecast["Year"],
                y=state_forecast["Inclusion_Index"],
                mode='lines+markers+text',
                name='ML Forecast (2025-2030)',
                line=dict(color='#f5576c', width=4, dash='dash'),
                marker=dict(size=10, color='#f5576c'),
                fill='tozeroy',
                fillcolor='rgba(245, 87, 108, 0.15)',
                text=[f"{x:.1f}" for x in state_forecast["Inclusion_Index"]],
                textposition="top center",
                textfont=dict(size=10, color='#f5576c')
            ))

            fig_forecast.update_layout(
                title=f"<b>{selected_state} - Historical & Forecast Trajectory</b>",
                height=400,
                xaxis_title="Year",
                yaxis_title="Inclusion Index Score",
                hovermode='x unified',
                yaxis_range=[0, 100]
            )

            st.plotly_chart(fig_forecast, use_container_width=True)

        with col1:
            # Forecast table
            st.markdown("### 📊 DETAILED FORECAST DATA")
            forecast_display = state_forecast[['Year', 'Inclusion_Index']].copy()
            forecast_display['Inclusion_Index'] = forecast_display['Inclusion_Index'].round(2)

            st.dataframe(
                forecast_display,
                use_container_width=True,
                hide_index=True,
                column_config={
                    "Year": st.column_config.NumberColumn("Year", width="small"),
                    "Inclusion_Index": st.column_config.NumberColumn("Score", format="%.2f", width="medium")
                }
            )

        # Growth metrics
        if len(state_forecast) > 1:
            start_val = state_forecast.iloc[0]["Inclusion_Index"]
            end_val = state_forecast.iloc[-1]["Inclusion_Index"]
            growth = ((end_val - start_val) / start_val * 100) if start_val != 0 else 0
            yearly_avg = (end_val - start_val) / 6

            col1, col2, col3, col4 = st.columns(4)

            with col1:
                st.markdown(f"""<div class="kpi-box" style="background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);"><h3>{start_val:.1f}</h3><p>2025 Projection</p></div>""", unsafe_allow_html=True)

            with col2:
                st.markdown(f"""<div class="kpi-box" style="background: linear-gradient(135deg, #4facfe 0%, #00f2fe 100%);"><h3>{end_val:.1f}</h3><p>2030 Projection</p></div>""", unsafe_allow_html=True)

            with col3:
                st.markdown(f"""<div class="kpi-box" style="background: linear-gradient(135deg, #00d2d3 0%, #00ffa3 100%);"><h3>{growth:+.1f}%</h3><p>Total Growth</p></div>""", unsafe_allow_html=True)

            with col4:
                st.markdown(f"""<div class="kpi-box" style="background: linear-gradient(135deg, #fa709a 0%, #fee140 100%);"><h3>{yearly_avg:+.2f}</h3><p>Annual Avg</p></div>""", unsafe_allow_html=True)

    st.markdown('</div>', unsafe_allow_html=True)

# ========== PAGE 5: COMPARATIVE INSIGHTS ==========
elif page == "⚖️ COMPARATIVE INSIGHTS":

    st.markdown('<div class="tab-content">', unsafe_allow_html=True)
    st.markdown("### ⚖️ COMPARE UP TO 5 STATES")

    states_to_compare = st.multiselect(
        "Select states to compare:",
        sorted(df["State"].unique()),
        default=[selected_state],
        max_selections=5,
        key="compare_states"
    )

    if states_to_compare:
        comparison_data = combined_df[combined_df["State"].isin(states_to_compare)]

        # Trend comparison
        fig_compare = px.line(
            comparison_data,
            x="Year",
            y="Inclusion_Index",
            color="State",
            markers=True,
            title="<b>Multi-State Inclusion Index Trajectory</b>",
            height=450
        )

        fig_compare.update_traces(line=dict(width=3), marker=dict(size=8))
        fig_compare.update_layout(hovermode='x unified', yaxis_range=[0, 100])
        st.plotly_chart(fig_compare, use_container_width=True)

        # Rankings comparison
        st.markdown("---")
        st.markdown("### 🏆 COMPARATIVE RANKINGS (2024)")

        latest_comparison = comparison_data[
            comparison_data["Year"] == comparison_data["Year"].max()
        ].sort_values("Inclusion_Index", ascending=False)

        latest_comparison["Rank"] = range(1, len(latest_comparison) + 1)

        fig_comp_bar = px.bar(
            latest_comparison,
            x="State",
            y="Inclusion_Index",
            color="Inclusion_Index",
            color_continuous_scale="Viridis",
            title="<b>2024 Comparative Performance</b>",
            labels={"Inclusion_Index": "Score"},
            height=400
        )

        fig_comp_bar.update_layout(showlegend=False, xaxis_tickangle=-45)
        st.plotly_chart(fig_comp_bar, use_container_width=True)

    st.markdown('</div>', unsafe_allow_html=True)

# ========== PAGE 6: MACRO TRENDS ==========
elif page == "🌍 MACRO TRENDS":

    st.markdown('<div class="tab-content">', unsafe_allow_html=True)
    st.markdown("### 🌍 INDIA'S FINANCIAL INCLUSION JOURNEY")

    national_trend = combined_df.groupby("Year")["Inclusion_Index"].agg(['mean', 'min', 'max', 'std']).reset_index()

    fig_national = go.Figure()

    fig_national.add_trace(go.Scatter(
        x=national_trend["Year"],
        y=national_trend["max"],
        mode='lines',
        name='Maximum (Best State)',
        line=dict(color='rgba(0,255,0,0.3)', width=1),
        showlegend=False
    ))

    fig_national.add_trace(go.Scatter(
        x=national_trend["Year"],
        y=national_trend["min"],
        mode='lines',
        name='Minimum (Emerging State)',
        line=dict(color='rgba(255,0,0,0.3)', width=1),
        fill='tonexty',
        fillcolor='rgba(0,100,200,0.2)',
        showlegend=False
    ))

    fig_national.add_trace(go.Scatter(
        x=national_trend["Year"],
        y=national_trend["mean"],
        mode='lines+markers',
        name='National Average',
        line=dict(color='#667eea', width=4),
        marker=dict(size=10, color='#667eea'),
        fill='tozeroy',
        fillcolor='rgba(102, 126, 234, 0.15)'
    ))

    fig_national.update_layout(
        title="<b>India's Financial Inclusion - Macro Trajectory (2018-2030)</b>",
        height=450,
        xaxis_title="Year",
        yaxis_title="Inclusion Index Score",
        hovermode='x unified',
        yaxis_range=[0, 100],
        legend=dict(x=0.02, y=0.98)
    )

    st.plotly_chart(fig_national, use_container_width=True)

    st.markdown("---")

    col1, col2 = st.columns(2)

    with col1:
        st.markdown("### 📊 NATIONAL STATISTICS")
        st.dataframe(
            national_trend.round(2),
            use_container_width=True,
            hide_index=True,
            column_config={
                "Year": st.column_config.NumberColumn("Year", width="medium"),
                "mean": st.column_config.NumberColumn("Average", format="%.2f", width="medium"),
                "min": st.column_config.NumberColumn("Minimum", format="%.2f", width="medium"),
                "max": st.column_config.NumberColumn("Maximum", format="%.2f", width="medium"),
                "std": st.column_config.NumberColumn("Std Dev", format="%.2f", width="medium")
            }
        )

    with col2:
        st.markdown("### 📈 DISTRIBUTION ANALYSIS")

        year_options = st.selectbox("Select Year:", sorted(combined_df["Year"].unique()), key="year_select")
        year_data = combined_df[combined_df["Year"] == year_options]

        fig_dist = px.histogram(
            year_data,
            x="Inclusion_Index",
            nbins=12,
            color_discrete_sequence=['#667eea'],
            title=f"<b>State Distribution - {year_options}</b>",
            labels={"Inclusion_Index": "Score"},
            height=400
        )

        fig_dist.add_vline(
            x=year_data["Inclusion_Index"].mean(),
            line_dash="dash",
            line_color="red",
            annotation_text=f"Mean: {year_data['Inclusion_Index'].mean():.1f}"
        )

        fig_dist.update_layout(showlegend=False)
        st.plotly_chart(fig_dist, use_container_width=True)

    st.markdown('</div>', unsafe_allow_html=True)
# ========== PAGE 7: AI CHATBOT ==========
# Add this to app.py at the end before running

def get_chatbot_response(user_input, df, combined_df, convergence_df, validation_df):
    """Generate AI chatbot responses based on project data"""
    
    user_input_lower = user_input.lower()
    
    # Get latest year data for responses
    latest_year = df['Year'].max()
    latest_data = df[df['Year'] == latest_year]
    top_state = latest_data.nlargest(1, 'Inclusion_Index')['State'].values[0]
    top_score = latest_data['Inclusion_Index'].max()
    worst_state = latest_data.nsmallest(1, 'Inclusion_Index')['State'].values[0]
    worst_score = latest_data['Inclusion_Index'].min()
    nat_avg = latest_data['Inclusion_Index'].mean()
    
    # Predefined Q&A with multiple keyword variations
    qa_responses = [
        # Top performers
        (["top", "performer", "best"], f"🥇 **Top Performing State:** The top performing state is **{top_state}** with a score of **{top_score:.2f}** in 2024. This state consistently demonstrates strong digital financial infrastructure and high literacy rates."),
        
        # Average metrics
        (["average", "national"], f"📊 **National Average:** The national average Inclusion Index for 2024 is **{nat_avg:.2f}**. This represents steady progress in financial inclusion across all 28 states."),
        
        # Forecasts
        (["2030", "forecast", "predict"], f"🔮 **2030 Forecasts:** Our ARIMA models predict India's financial inclusion index will improve by approximately **15-25%** by 2030. States like Kerala, Tamil Nadu, and Karnataka are expected to reach scores above 85, while emerging states are projected to catch up rapidly."),
        
        # Best and worst
        (["worst", "lowest", "emerging"], f"📍 **Emerging State:** The state with the lowest inclusion index in 2024 is **{worst_state}** with a score of **{worst_score:.2f}**. However, our forecasts show significant improvement potential for this state."),
        
        # Model accuracy
        (["model", "accuracy", "mape", "error"], f"🎯 **Model Accuracy:** Our ARIMA(1,1,1) model achieved an average **MAPE of 0.64%**, indicating excellent forecast accuracy. This model was selected after testing multiple configurations for optimal performance."),
        
        # Convergence
        (["convergence", "divergence", "converging"], f"📈 **Convergence Analysis:** Approximately 60% of states demonstrate convergence (reducing gap) in financial inclusion, while 40% show divergence. States with strong digital infrastructure are converging faster than emerging states."),
        
        # States ranking
        (["top 5", "ranking", "best 5"], f"🏆 **Top 5 States by 2030 Prediction:**\n1. **Kerala** - Expected to lead\n2. **Tamil Nadu** - Strong performer\n3. **Himachal Pradesh** - Steady growth\n4. **Sikkim** - Emerging leader\n5. **Punjab** - Consistent progress\n\nThese states demonstrate consistent growth and strong financial inclusion policies."),
        
        # Definitions
        (["definition", "what is", "index", "mean"], f"📚 **Financial Inclusion Index:** The Financial Inclusion Index measures a state's progress in providing financial services to all citizens. It includes:\n- Banking access\n- Digital payments\n- Insurance coverage\n- Credit availability\n\nScores range from 0-100, with higher values indicating better inclusion."),
        
        # Growth trends
        (["growth", "trend", "progress", "increase"], f"📈 **Growth Trends (2018-2024):** India's financial inclusion has grown significantly:\n- National average: **45 → 60+** points\n- Percentage growth: **Over 30%**\n- Acceleration: **Expected to continue through 2030**"),
        
        # Data coverage
        (["states", "covered", "which", "how many"], f"🗺️ **Data Coverage:** Our analysis covers:\n- **All 28 states** of India\n- **Historical data:** 2018-2024\n- **Forecasted data:** 2025-2030\n- **Total time span:** 13 years"),
        
        # Project info
        (["project", "about", "analysis"], f"🎯 **Project Overview:** This is a comprehensive Financial Inclusion Analysis for India with:\n- **28 states analyzed**\n- **ARIMA-based forecasting** (0.64% MAPE accuracy)\n- **13-year dataset** (2018-2030)\n- **Convergence analysis** and trend predictions"),
    ]
    
    # Check for keyword matches
    for keywords, response in qa_responses:
        for keyword in keywords:
            if keyword in user_input_lower:
                return response
    
    # If no exact match, provide a helpful default
    return "I can help you with questions about:\n📊 **Top performers** and rankings\n📈 **2030 forecasts** and predictions\n📉 **Growth trends** and progress\n🎯 **Model accuracy** and MAPE\n🗺️ **Data coverage** and scope\n🏛️ **Financial inclusion** definition\n\nTry asking specific questions like:\n- \"Which state is the top performer?\"\n- \"What are the 2030 forecasts?\"\n- \"Show me the top 5 states\"\n- \"What's the model accuracy?\""


if page == "💬 AI CHATBOT":
    st.markdown('<div class="tab-content">', unsafe_allow_html=True)
    
    st.markdown("""
    <div class="main-header" style="background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); padding: 2rem;">
        <h1>💬 AI CHATBOT - Financial Inclusion Q&A</h1>
        <p>Ask me anything about India's financial inclusion data, forecasts, and insights!</p>
    </div>
    """, unsafe_allow_html=True)
    
    # Create two columns
    col1, col2 = st.columns([2, 1])
    
    with col2:
        st.markdown("### 🎯 PREDEFINED QUESTIONS")
        st.markdown("Click a question to explore:")
        
        predefined_questions = [
            "Which state is the top performer?",
            "What's the national average score?",
            "What are 2030 forecasts?",
            "Show me top 5 states ranking",
            "What's the model accuracy?",
            "How is convergence analysis?",
            "Define Financial Inclusion Index",
            "Show recent growth trends",
            "Which states are covered?"
        ]
        
        for i, q in enumerate(predefined_questions):
            if st.button(f"❓ {q}", key=f"predefined_q_{i}", use_container_width=True):
                st.session_state.user_question = q
    
    with col1:
        st.markdown("### 💬 CHAT INTERFACE")
        
        # Initialize chat history if not exists
        if "messages" not in st.session_state:
            st.session_state.messages = []
        
        # Display chat history
        chat_container = st.container()
        with chat_container:
            for message in st.session_state.messages:
                if message["role"] == "user":
                    st.markdown(f"""
                    <div style="background: #3B82F6; color: white; padding: 12px; border-radius: 10px; margin: 8px 0; text-align: right;">
                        <b>You:</b> {message["content"]}
                    </div>
                    """, unsafe_allow_html=True)
                else:
                    st.markdown(f"""
                    <div style="background: #1E293B; color: #F1F5F9; padding: 12px; border-radius: 10px; margin: 8px 0; border-left: 4px solid #06B6D4;">
                        <b>🤖 Bot:</b> {message["content"]}
                    </div>
                    """, unsafe_allow_html=True)
        
        # User input
        st.markdown("---")
        
        # Check if there's a predefined question to process
        if "user_question" in st.session_state and st.session_state.user_question:
            user_query = st.session_state.user_question
            st.session_state.user_question = None  # Reset after processing
        else:
            user_query = st.text_input("Ask me a question:", placeholder="Type your question here...", key="chat_input", value="")
        
        # Process only if query is new
        if user_query:
            # Check if this is a new question (not already in chat history)
            last_user_message = None
            for msg in reversed(st.session_state.messages):
                if msg["role"] == "user":
                    last_user_message = msg["content"]
                    break
            
            # Only process if this is different from the last user message
            if user_query != last_user_message:
                # Add user message to history
                st.session_state.messages.append({"role": "user", "content": user_query})
                
                # Get bot response
                bot_response = get_chatbot_response(user_query, df, combined_df, convergence_df, validation_df)
                st.session_state.messages.append({"role": "assistant", "content": bot_response})
                
                st.rerun()
    
    # Statistics section
    st.markdown("---")
    st.markdown("### 📊 QUICK STATISTICS")
    
    stat_col1, stat_col2, stat_col3, stat_col4 = st.columns(4)
    
    latest_year_data = df[df['Year'] == df['Year'].max()]
    
    with stat_col1:
        st.metric("🏆 Top Score", f"{latest_year_data['Inclusion_Index'].max():.1f}")
    
    with stat_col2:
        st.metric("📈 National Avg", f"{latest_year_data['Inclusion_Index'].mean():.1f}")
    
    with stat_col3:
        st.metric("📍 States Tracked", "28")
    
    with stat_col4:
        avg_mape = validation_df["MAPE"].mean()
        st.metric("🎯 Model MAPE", f"{avg_mape:.2f}%")
    
    # Information cards
    st.markdown("---")
    st.markdown("### ℹ️ ABOUT THIS CHATBOT")
    
    info_col1, info_col2, info_col3 = st.columns(3)
    
    with info_col1:
        st.markdown("""
        <div class="kpi-box">
            <h4>📚 Data Coverage</h4>
            <p>2018-2030 (2018-2024 historical data, 2025-2030 forecasted using ARIMA models)</p>
        </div>
        """, unsafe_allow_html=True)
    
    with info_col2:
        st.markdown("""
        <div class="kpi-box">
            <h4>🔬 Methodology</h4>
            <p>ARIMA time series forecasting with per-state optimization. Average MAPE: 0.64%</p>
        </div>
        """, unsafe_allow_html=True)
    
    with info_col3:
        st.markdown("""
        <div class="kpi-box">
            <h4>🎯 Purpose</h4>
            <p>Analyze and predict India's financial inclusion progress across all states</p>
        </div>
        """, unsafe_allow_html=True)
    
    st.markdown('</div>', unsafe_allow_html=True)
