import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import json
from state_fundamentals import STATE_FUNDAMENTALS

# Set page config
st.set_page_config(
    page_title="India Financial Inclusion Dashboard",
    page_icon="🇮🇳",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Enhanced CSS with better styling
st.markdown("""
    <style>
    .main-header {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        padding: 2rem;
        border-radius: 15px;
        margin-bottom: 2rem;
        text-align: center;
        box-shadow: 0 8px 32px rgba(0,0,0,0.1);
    }
    .metric-card {
        background: linear-gradient(135deg, #f5f7fa 0%, #c3cfe2 100%);
        padding: 1.5rem;
        border-radius: 12px;
        box-shadow: 0 4px 15px rgba(0,0,0,0.1);
        border-left: 5px solid #667eea;
        margin: 0.5rem 0;
    }
    .state-info-card {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        padding: 1.5rem;
        border-radius: 12px;
        margin: 1rem 0;
        box-shadow: 0 4px 15px rgba(0,0,0,0.2);
    }
    .fundamental-card {
        background: linear-gradient(135deg, #f093fb 0%, #f5576c 100%);
        color: white;
        padding: 1.5rem;
        border-radius: 12px;
        margin: 1rem 0;
        box-shadow: 0 4px 15px rgba(0,0,0,0.2);
    }
    .forecast-card {
        background: linear-gradient(135deg, #4facfe 0%, #00f2fe 100%);
        color: white;
        padding: 1.5rem;
        border-radius: 12px;
        margin: 1rem 0;
        box-shadow: 0 4px 15px rgba(0,0,0,0.2);
    }
    .tab-content {
        background: #f8f9fa;
        padding: 2rem;
        border-radius: 15px;
        margin: 1rem 0;
        box-shadow: 0 4px 20px rgba(0,0,0,0.05);
    }
    .map-container {
        background: white;
        padding: 1rem;
        border-radius: 12px;
        box-shadow: 0 4px 15px rgba(0,0,0,0.1);
        margin: 1rem 0;
    }
    </style>
""", unsafe_allow_html=True)

# Enhanced Main Header
st.markdown("""
<div class="main-header">
    <h1>🇮🇳 India Financial Inclusion Index Dashboard</h1>
    <h3>Comprehensive Analysis of India's Financial Inclusion Journey</h3>
    <p><strong>Historical Data (2018-2024) | ML Forecasts (2025-2030)</strong></p>
    <p>Interactive Map • State Fundamentals • Performance Analytics • Future Projections</p>
</div>
""", unsafe_allow_html=True)

# Load Data
@st.cache_data
def load_data():
    df = pd.read_excel("final_inclusion_2030.xlsx")
    kpi_df = pd.read_excel("inclusion_index_output.xlsx")
    return df, kpi_df

df, kpi_df = load_data()

# Separate historical and forecast data
historical_df = df[df["Year"] <= 2024]
forecast_df = df[df["Year"] > 2024]
combined_df = df.copy()

# Sidebar Navigation
st.sidebar.markdown("## 🎯 Navigation")
page = st.sidebar.radio("Select View", [
    "Interactive Map 🗺️",
    "Dashboard Overview 📊",
    "State Analysis 🔍",
    "Forecasts (2025-2030) 🔮",
    "State Comparison ⚖️",
    "National Trends 🌍"
])

# Sidebar Filters
st.sidebar.markdown("---")
st.sidebar.markdown("## 🔍 Filters")
selected_state = st.sidebar.selectbox(
    "Select State",
    sorted(df["State"].unique()),
    key="state_select"
)

# Filter data
state_data = combined_df[combined_df["State"] == selected_state].sort_values("Year")
state_historical = historical_df[historical_df["State"] == selected_state].sort_values("Year")
state_forecast = forecast_df[forecast_df["State"] == selected_state].sort_values("Year")
kpi_state = kpi_df[kpi_df["State"] == selected_state]

# ========== PAGE 0: INTERACTIVE MAP ==========
if page == "Interactive Map 🗺️":

    st.markdown("## 🗺️ Interactive India Map")
    st.markdown("**Click on any state to explore its financial inclusion profile**")

    # Get latest year data for map
    latest_year = combined_df["Year"].max()
    map_data = combined_df[combined_df["Year"] == latest_year].copy()

    # Create state coordinates for India map (simplified)
    state_coords = {
        'Andhra Pradesh': [79.74, 15.91],
        'Arunachal Pradesh': [94.72, 28.22],
        'Assam': [92.94, 26.20],
        'Bihar': [85.31, 25.10],
        'Chhattisgarh': [81.87, 21.28],
        'Goa': [74.12, 15.30],
        'Gujarat': [71.19, 22.26],
        'Haryana': [76.09, 29.06],
        'Himachal Pradesh': [77.17, 31.10],
        'Jharkhand': [85.28, 23.61],
        'Karnataka': [75.71, 15.32],
        'Kerala': [76.27, 10.85],
        'Madhya Pradesh': [78.66, 22.97],
        'Maharashtra': [75.71, 19.75],
        'Manipur': [93.91, 24.66],
        'Meghalaya': [91.37, 25.47],
        'Mizoram': [92.94, 23.16],
        'Nagaland': [94.56, 26.16],
        'Odisha': [84.42, 20.95],
        'Punjab': [75.34, 31.15],
        'Rajasthan': [74.22, 27.02],
        'Sikkim': [88.51, 27.53],
        'Tamil Nadu': [78.66, 11.13],
        'Telangana': [79.02, 18.11],
        'Tripura': [91.99, 23.94],
        'Uttar Pradesh': [80.95, 26.85],
        'Uttarakhand': [79.02, 30.07],
        'West Bengal': [87.85, 22.99]
    }

    # Add coordinates to map data
    map_data['lon'] = map_data['State'].map(lambda x: state_coords.get(x, [0, 0])[0])
    map_data['lat'] = map_data['State'].map(lambda x: state_coords.get(x, [0, 0])[1])

    # Create scatter map
    fig_map = px.scatter_mapbox(
        map_data,
        lat="lat",
        lon="lon",
        size="Inclusion_Index",
        size_max=30,
        color="Inclusion_Index",
        color_continuous_scale="RdYlGn",
        hover_name="State",
        hover_data={
            "Inclusion_Index": ":.2f",
            "lat": False,
            "lon": False
        },
        zoom=4,
        center={"lat": 20.5937, "lon": 78.9629},
        mapbox_style="carto-positron",
        title=f"India Financial Inclusion Index - {latest_year}"
    )

    fig_map.update_layout(
        height=600,
        margin={"r":0,"t":50,"l":0,"b":0}
    )

    # Map container
    st.markdown('<div class="map-container">', unsafe_allow_html=True)
    st.plotly_chart(fig_map, use_container_width=True)
    st.markdown('</div>', unsafe_allow_html=True)

    # State selector from map clicks
    st.markdown("### 🎯 Select State for Detailed Analysis")

    # Create columns for state selection
    col1, col2 = st.columns([2, 1])

    with col1:
        selected_state_map = st.selectbox(
            "Choose a state to explore:",
            sorted(df["State"].unique()),
            key="map_state_select"
        )

    with col2:
        if st.button("🔍 Analyze State", key="analyze_btn"):
            st.session_state.selected_state = selected_state_map
            st.rerun()

    # Display state information if selected
    if selected_state_map:
        state_info = STATE_FUNDAMENTALS.get(selected_state_map, {})

        # State header
        st.markdown(f"""
        <div class="state-info-card">
            <h2>📍 {selected_state_map}</h2>
            <h4>Capital: {state_info.get('capital', 'N/A')}</h4>
            <p><strong>Population:</strong> {state_info.get('population', 'N/A')} | <strong>Area:</strong> {state_info.get('area', 'N/A')}</p>
            <p><strong>Literacy Rate:</strong> {state_info.get('literacy_rate', 'N/A')} | <strong>GDP Contribution:</strong> {state_info.get('gdp_contribution', 'N/A')}</p>
        </div>
        """, unsafe_allow_html=True)

        # Fundamentals
        if state_info:
            st.markdown(f"""
            <div class="fundamental-card">
                <h3>🏛️ State Fundamentals</h3>
                <p><strong>Foundation:</strong> {state_info.get('foundation', 'N/A')}</p>
                <p><strong>Key Sectors:</strong> {', '.join(state_info.get('key_sectors', []))}</p>
                <p><strong>Strengths:</strong> {', '.join(state_info.get('strengths', []))}</p>
                <p><strong>Key Cities:</strong> {', '.join(state_info.get('key_cities', []))}</p>
                <p><strong>Cultural Heritage:</strong> {state_info.get('cultural_heritage', 'N/A')}</p>
            </div>
            """, unsafe_allow_html=True)

        # Financial Inclusion Data
        state_map_data = combined_df[combined_df["State"] == selected_state_map]
        current_score = state_map_data[state_map_data["Year"] == state_map_data["Year"].max()]["Inclusion_Index"].values[0]

        st.markdown(f"""
        <div class="forecast-card">
            <h3>💰 Financial Inclusion Profile</h3>
            <h2 style="color: white; font-size: 2.5em;">{current_score:.1f}</h2>
            <p>Current Inclusion Index Score (2024)</p>
        </div>
        """, unsafe_allow_html=True)

        # Quick charts
        col1, col2 = st.columns(2)

        with col1:
            # Trend chart
            fig_trend = px.line(
                state_map_data,
                x="Year",
                y="Inclusion_Index",
                markers=True,
                title=f"{selected_state_map} - Inclusion Trend"
            )
            fig_trend.update_layout(height=300)
            st.plotly_chart(fig_trend, use_container_width=True)

        with col2:
            # Forecast vs Historical
            hist_data = state_map_data[state_map_data["Year"] <= 2024]
            forecast_data_map = state_map_data[state_map_data["Year"] > 2024]

            fig_combined = go.Figure()

            if not hist_data.empty:
                fig_combined.add_trace(go.Scatter(
                    x=hist_data["Year"],
                    y=hist_data["Inclusion_Index"],
                    mode='lines+markers',
                    name='Historical',
                    line=dict(color='#1f77b4', width=3)
                ))

            if not forecast_data_map.empty:
                fig_combined.add_trace(go.Scatter(
                    x=forecast_data_map["Year"],
                    y=forecast_data_map["Inclusion_Index"],
                    mode='lines+markers',
                    name='Forecast',
                    line=dict(color='#ff7f0e', width=3, dash='dash')
                ))

            fig_combined.update_layout(
                title=f"{selected_state_map} - Historical vs Forecast",
                height=300,
                showlegend=True
            )
            st.plotly_chart(fig_combined, use_container_width=True)

# ========== PAGE 1: DASHBOARD OVERVIEW ==========
if page == "Dashboard Overview 📊":

    st.markdown('<div class="tab-content">', unsafe_allow_html=True)

    # Get latest year data
    latest_year = combined_df["Year"].max()
    latest_data = combined_df[combined_df["Year"] == latest_year].sort_values(
        "Inclusion_Index", ascending=False
    )

    # Enhanced National Overview with Cards
    st.markdown("### 🌍 National Overview - 2024")

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        avg_index = latest_data["Inclusion_Index"].mean()
        st.markdown(f"""
        <div class="metric-card">
            <h3>🏆 National Average</h3>
            <h2 style="color: #667eea; font-size: 2.5em;">{avg_index:.1f}</h2>
            <p>Financial Inclusion Index</p>
        </div>
        """, unsafe_allow_html=True)

    with col2:
        top_state = latest_data.iloc[0]
        st.markdown(f"""
        <div class="metric-card">
            <h3>🥇 Top Performer</h3>
            <h2 style="color: #28a745; font-size: 2em;">{top_state['State'][:15]}</h2>
            <p>Score: {top_state['Inclusion_Index']:.1f}</p>
        </div>
        """, unsafe_allow_html=True)

    with col3:
        bottom_state = latest_data.iloc[-1]
        st.markdown(f"""
        <div class="metric-card">
            <h3>📈 Improvement Focus</h3>
            <h2 style="color: #dc3545; font-size: 2em;">{bottom_state['State'][:15]}</h2>
            <p>Score: {bottom_state['Inclusion_Index']:.1f}</p>
        </div>
        """, unsafe_allow_html=True)

    with col4:
        total_states = len(latest_data)
        states_above_avg = len(latest_data[latest_data["Inclusion_Index"] > avg_index])
        st.markdown(f"""
        <div class="metric-card">
            <h3>🗺️ States Tracked</h3>
            <h2 style="color: #6f42c1; font-size: 2.5em;">{total_states}</h2>
            <p>{states_above_avg} above national average</p>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("---")

    # Enhanced State Analysis Section
    col1, col2 = st.columns([2, 1])

    with col1:
        st.markdown(f"### 📈 {selected_state} - Comprehensive Analysis")

        # Combined historical + forecast chart with enhanced styling
        fig_combined = go.Figure()

        # Add historical data
        if not state_historical.empty:
            fig_combined.add_trace(go.Scatter(
                x=state_historical["Year"],
                y=state_historical["Inclusion_Index"],
                mode='lines+markers',
                name='Historical (2018-2024)',
                line=dict(color='#1f77b4', width=4),
                marker=dict(size=8, color='#1f77b4'),
                fill='tozeroy',
                fillcolor='rgba(31, 119, 180, 0.1)'
            ))

        # Add forecast data
        if not state_forecast.empty:
            fig_combined.add_trace(go.Scatter(
                x=state_forecast["Year"],
                y=state_forecast["Inclusion_Index"],
                mode='lines+markers',
                name='ML Forecast (2025-2030)',
                line=dict(color='#ff7f0e', width=4, dash='dash'),
                marker=dict(size=8, color='#ff7f0e'),
                fill='tozeroy',
                fillcolor='rgba(255, 127, 14, 0.1)'
            ))

        fig_combined.update_layout(
            hovermode='x unified',
            height=450,
            showlegend=True,
            yaxis_title="Inclusion Index Score",
            xaxis_title="Year",
            plot_bgcolor='rgba(0,0,0,0)',
            paper_bgcolor='rgba(0,0,0,0)',
            font=dict(size=12)
        )

        st.plotly_chart(fig_combined, use_container_width=True)

    with col2:
        # State fundamentals card
        state_info = STATE_FUNDAMENTALS.get(selected_state, {})

        st.markdown(f"""
        <div class="state-info-card">
            <h3>📍 {selected_state}</h3>
            <p><strong>Capital:</strong> {state_info.get('capital', 'N/A')}</p>
            <p><strong>Population:</strong> {state_info.get('population', 'N/A')}</p>
            <p><strong>Area:</strong> {state_info.get('area', 'N/A')}</p>
            <p><strong>Literacy:</strong> {state_info.get('literacy_rate', 'N/A')}</p>
        </div>
        """, unsafe_allow_html=True)

        # Current score card
        if not state_data.empty:
            current_index = state_data[state_data["Year"] == state_data["Year"].max()]["Inclusion_Index"].values[0]
            rank = latest_data[latest_data["State"] == selected_state].index[0] + 1

            st.markdown(f"""
            <div class="forecast-card">
                <h3>💰 Current Status</h3>
                <h1 style="color: white; font-size: 3em;">{current_index:.1f}</h1>
                <p>2024 Inclusion Score</p>
                <p><strong>National Rank:</strong> #{rank} of {total_states}</p>
            </div>
            """, unsafe_allow_html=True)

    st.markdown("---")

    # Rankings and Top Performers
    col1, col2 = st.columns(2)

    with col1:
        st.markdown("### 🏆 Top 10 States (2024)")
        top_10 = latest_data.head(10).reset_index(drop=True)
        top_10["Rank"] = range(1, 11)

        # Enhanced table with styling
        st.dataframe(
            top_10[["Rank", "State", "Inclusion_Index"]],
            use_container_width=True,
            hide_index=True,
            column_config={
                "Rank": st.column_config.NumberColumn("Rank", width="small"),
                "State": st.column_config.TextColumn("State", width="medium"),
                "Inclusion_Index": st.column_config.NumberColumn("Score", format="%.1f", width="small")
            }
        )

    with col2:
        st.markdown("### 📊 Performance Distribution")

        # Create histogram of inclusion scores
        fig_dist = px.histogram(
            latest_data,
            x="Inclusion_Index",
            nbins=10,
            color_discrete_sequence=['#667eea'],
            title="State Performance Distribution",
            labels={"Inclusion_Index": "Inclusion Score"}
        )

        fig_dist.add_vline(
            x=avg_index,
            line_dash="dash",
            line_color="red",
            annotation_text=f"National Average: {avg_index:.1f}"
        )

        fig_dist.update_layout(height=350, showlegend=False)
        st.plotly_chart(fig_dist, use_container_width=True)

    st.markdown('</div>', unsafe_allow_html=True)

# ========== PAGE 2: STATE ANALYSIS ==========
elif page == "State Analysis 🔍":

    st.markdown('<div class="tab-content">', unsafe_allow_html=True)

    # Get state fundamentals
    state_info = STATE_FUNDAMENTALS.get(selected_state, {})

    # State Header with Fundamentals
    st.markdown(f"""
    <div class="state-info-card">
        <h1>📍 {selected_state} - Comprehensive Analysis</h1>
        <div style="display: grid; grid-template-columns: 1fr 1fr 1fr; gap: 20px; margin-top: 20px;">
            <div>
                <h4>🏛️ Capital</h4>
                <p>{state_info.get('capital', 'N/A')}</p>
            </div>
            <div>
                <h4>👥 Population</h4>
                <p>{state_info.get('population', 'N/A')}</p>
            </div>
            <div>
                <h4>📐 Area</h4>
                <p>{state_info.get('area', 'N/A')}</p>
            </div>
        </div>
        <div style="display: grid; grid-template-columns: 1fr 1fr; gap: 20px; margin-top: 15px;">
            <div>
                <h4>📚 Literacy Rate</h4>
                <p>{state_info.get('literacy_rate', 'N/A')}</p>
            </div>
            <div>
                <h4>💰 GDP Contribution</h4>
                <p>{state_info.get('gdp_contribution', 'N/A')}</p>
            </div>
        </div>
    </div>
    """, unsafe_allow_html=True)

    # State Fundamentals Card
    if state_info:
        st.markdown(f"""
        <div class="fundamental-card">
            <h2>🏛️ State Fundamentals & Heritage</h2>
            <div style="display: grid; grid-template-columns: 1fr 1fr; gap: 20px;">
                <div>
                    <h4>📜 Foundation</h4>
                    <p>{state_info.get('foundation', 'N/A')}</p>
                </div>
                <div>
                    <h4>🎯 Key Sectors</h4>
                    <p>{', '.join(state_info.get('key_sectors', []))}</p>
                </div>
            </div>
            <div style="margin-top: 15px;">
                <h4>💪 Core Strengths</h4>
                <p>{', '.join(state_info.get('strengths', []))}</p>
            </div>
            <div style="margin-top: 15px;">
                <h4>🏙️ Major Cities</h4>
                <p>{', '.join(state_info.get('key_cities', []))}</p>
            </div>
            <div style="margin-top: 15px;">
                <h4>🎭 Cultural Heritage</h4>
                <p>{state_info.get('cultural_heritage', 'N/A')}</p>
            </div>
        </div>
        """, unsafe_allow_html=True)

    # Financial Inclusion Analysis
    st.markdown("### 💰 Financial Inclusion Analysis")

    col1, col2 = st.columns([2, 1])

    with col1:
        # Enhanced KPI Breakdown
        st.markdown("#### 📊 KPI Performance Breakdown")

        if not kpi_state.empty:
            latest_kpi = kpi_state.iloc[-1]
            kpi_cols = [col for col in latest_kpi.index if col not in ["State", "Year", "Inclusion_Index"]]

            if len(kpi_cols) > 0:
                kpi_data = latest_kpi[kpi_cols].sort_values(ascending=False)

                fig_kpi = px.bar(
                    x=kpi_data.values,
                    y=kpi_data.index,
                    orientation='h',
                    color=kpi_data.values,
                    color_continuous_scale="RdYlGn",
                    height=400,
                    title="KPI Components (Normalized 0-1 Scale)"
                )
                fig_kpi.update_layout(
                    showlegend=False,
                    xaxis_title="Performance Score",
                    yaxis_title="KPI Indicator"
                )
                st.plotly_chart(fig_kpi, use_container_width=True)

    with col2:
        # Strengths & Weaknesses with enhanced styling
        if not kpi_state.empty:
            latest_kpi = kpi_state.iloc[-1]
            kpi_cols = [col for col in latest_kpi.index if col not in ["State", "Year", "Inclusion_Index"]]
            kpi_data = latest_kpi[kpi_cols].sort_values(ascending=False)

            strengths = kpi_data.head(3)
            weaknesses = kpi_data.tail(3)

            st.markdown("#### ✅ Top 3 Strengths")
            for idx, (kpi, val) in enumerate(strengths.items(), 1):
                st.markdown(f"""
                <div style="background: linear-gradient(135deg, #d4edda 0%, #c3e6cb 100%);
                           padding: 10px; border-radius: 8px; margin: 5px 0; border-left: 4px solid #28a745;">
                    <strong>{idx}. {kpi}</strong><br>
                    <span style="color: #155724;">Score: {val*100:.1f}%</span>
                </div>
                """, unsafe_allow_html=True)

            st.markdown("#### ⚠️ Top 3 Areas for Improvement")
            for idx, (kpi, val) in enumerate(weaknesses.items(), 1):
                st.markdown(f"""
                <div style="background: linear-gradient(135deg, #f8d7da 0%, #f5c6cb 100%);
                           padding: 10px; border-radius: 8px; margin: 5px 0; border-left: 4px solid #dc3545;">
                    <strong>{idx}. {kpi}</strong><br>
                    <span style="color: #721c24;">Score: {val*100:.1f}%</span>
                </div>
                """, unsafe_allow_html=True)

    st.markdown("---")

    # Historical Performance
    st.markdown("### 📈 Historical Performance (2018-2024)")

    if not state_historical.empty:
        col1, col2 = st.columns([3, 1])

        with col1:
            fig_hist = px.line(
                state_historical,
                x="Year",
                y="Inclusion_Index",
                markers=True,
                height=350,
                title=f"{selected_state} - Historical Trend"
            )
            fig_hist.update_layout(
                yaxis_range=[0, 100],
                yaxis_title="Inclusion Index Score",
                xaxis_title="Year"
            )
            st.plotly_chart(fig_hist, use_container_width=True)

        with col2:
            # Performance metrics
            start_score = state_historical.iloc[0]["Inclusion_Index"]
            end_score = state_historical.iloc[-1]["Inclusion_Index"]
            change = end_score - start_score
            change_pct = (change / start_score * 100) if start_score != 0 else 0

            st.markdown(f"""
            <div class="metric-card">
                <h4>📊 Performance Metrics</h4>
                <p><strong>2018 Score:</strong> {start_score:.1f}</p>
                <p><strong>2024 Score:</strong> {end_score:.1f}</p>
                <p><strong>Change:</strong> {'↗️' if change > 0 else '↘️'} {change:+.1f} ({change_pct:+.1f}%)</p>
            </div>
            """, unsafe_allow_html=True)

    st.markdown('</div>', unsafe_allow_html=True)

# ========== PAGE 3: FORECASTS ==========
elif page == "Forecasts (2025-2030) 🔮":
    
    st.markdown(f"## 🔮 {selected_state} - ML Predictions (2025-2030)")
    st.info("📌 Forecasts generated using ARIMA (1,1,1) model trained on historical data")
    
    if not state_forecast.empty:
        col1, col2 = st.columns([2, 1])
        
        with col1:
            # Forecast trend
            fig_forecast = go.Figure()
            
            fig_forecast.add_trace(go.Scatter(
                x=state_forecast["Year"],
                y=state_forecast["Inclusion_Index"],
                mode='lines+markers',
                name='Forecast',
                line=dict(color='#ff7f0e', width=3),
                marker=dict(size=10),
                fill='tozeroy'
            ))
            
            fig_forecast.update_layout(
                height=400,
                yaxis_title="Inclusion Index Score",
                xaxis_title="Year",
                hovermode='x'
            )
            
            st.plotly_chart(fig_forecast, use_container_width=True)
        
        with col1:
            st.markdown("### 📊 Forecast Details")
            forecast_display = state_forecast.copy()
            forecast_display["Inclusion_Index"] = forecast_display["Inclusion_Index"].round(2)
            st.dataframe(
                forecast_display,
                use_container_width=True,
                hide_index=True
            )
            
            # Calculate growth
            if len(state_forecast) > 1:
                start_val = state_forecast.iloc[0]["Inclusion_Index"]
                end_val = state_forecast.iloc[-1]["Inclusion_Index"]
                growth = ((end_val - start_val) / start_val * 100) if start_val != 0 else 0
                
                col1, col2 = st.columns(2)
                with col1:
                    st.metric("2025 Projection", f"{start_val:.2f}", "Starting Point")
                with col2:
                    st.metric("2030 Projection", f"{end_val:.2f}", f"{growth:+.1f}%")
    else:
        st.warning(f"⚠️ No forecast data available for {selected_state}")

# ========== PAGE 4: STATE COMPARISON ==========
elif page == "State Comparison ⚖️":
    
    st.markdown("## 🔄 Compare States")
    
    # Multi-select for comparison
    states_to_compare = st.multiselect(
        "Select states to compare (max 5)",
        sorted(df["State"].unique()),
        default=[selected_state],
        max_selections=5
    )
    
    if states_to_compare:
        comparison_data = combined_df[combined_df["State"].isin(states_to_compare)]
        
        # Combined trend chart
        fig_compare = px.line(
            comparison_data,
            x="Year",
            y="Inclusion_Index",
            color="State",
            markers=True,
            height=450
        )
        
        fig_compare.update_layout(
            hovermode='x unified',
            yaxis_title="Inclusion Index Score"
        )
        
        st.plotly_chart(fig_compare, use_container_width=True)
        
        st.markdown("---")
        
        # Comparison table
        st.markdown("### 📊 Comparison Table - Latest Year")
        latest_comparison = comparison_data[
            comparison_data["Year"] == comparison_data["Year"].max()
        ].sort_values("Inclusion_Index", ascending=False)
        
        latest_comparison["Rank"] = range(1, len(latest_comparison) + 1)
        st.dataframe(
            latest_comparison[["Rank", "State", "Year", "Inclusion_Index"]],
            use_container_width=True,
            hide_index=True
        )

# ========== PAGE 5: NATIONAL TRENDS ==========
elif page == "National Trends 🌍":
    
    st.markdown("## 🌍 National Trends Analysis")
    
    # Overall trend
    national_trend = df.groupby("Year")["Inclusion_Index"].agg(['mean', 'min', 'max', 'std']).reset_index()
    
    fig_national = go.Figure()
    
    fig_national.add_trace(go.Scatter(
        x=national_trend["Year"],
        y=national_trend["mean"],
        mode='lines+markers',
        name='National Average',
        line=dict(color='#1f77b4', width=2),
        marker=dict(size=8)
    ))
    
    fig_national.add_trace(go.Scatter(
        x=national_trend["Year"],
        y=national_trend["max"],
        mode='lines',
        name='Highest State',
        line=dict(color='rgba(0,255,0,0.3)', width=1),
        showlegend=False
    ))
    
    fig_national.add_trace(go.Scatter(
        x=national_trend["Year"],
        y=national_trend["min"],
        mode='lines',
        name='Lowest State',
        line=dict(color='rgba(255,0,0,0.3)', width=1),
        fill='tonexty',
        fillcolor='rgba(0,100,200,0.2)',
        showlegend=False
    ))
    
    fig_national.update_layout(height=450, hovermode='x unified')
    st.plotly_chart(fig_national, use_container_width=True)
    
    st.markdown("---")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("### 📊 National Statistics")
        st.dataframe(national_trend, use_container_width=True, hide_index=True)
    
    with col2:
        st.markdown("### 📈 Distribution by Year")
        
        year_options = st.selectbox("Select Year", sorted(df["Year"].unique()))
        year_data = df[df["Year"] == year_options]
        
        fig_dist = px.histogram(
            year_data,
            x="Inclusion_Index",
            nbins=15,
            color_discrete_sequence=['#1f77b4'],
            height=400
        )
        
        st.plotly_chart(fig_dist, use_container_width=True)

# -----------------------------
# RANKING TABLE
# -----------------------------
st.subheader("🏆 State Ranking (Latest Year)")

latest_year = df["Year"].max()

ranking = df[df["Year"] == latest_year].sort_values(
    by="Inclusion_Index", ascending=False
)

ranking["Rank"] = range(1, len(ranking) + 1)

st.dataframe(ranking[["Rank", "State", "Inclusion_Index"]])

# -----------------------------
# TOP STATES CHART
# -----------------------------
st.subheader("📊 Top 10 States")

fig2 = px.bar(
    ranking.head(10),
    x="State",
    y="Inclusion_Index"
)

st.plotly_chart(fig2, use_container_width=True)

# -----------------------------
# FUNCTION: STRENGTHS & WEAKNESSES
# -----------------------------
def get_strengths_weaknesses(state_df):
    
    kpi_data = state_df.drop(columns=["State", "Year", "Inclusion_Index"])
    
    # Take latest year
    latest = kpi_data.iloc[-1]
    
    sorted_kpis = latest.sort_values(ascending=False)
    
    strengths = sorted_kpis.head(3)
    weaknesses = sorted_kpis.tail(3)
    
    return strengths, weaknesses, latest

# -----------------------------
# PERFORMANCE ANALYSIS
# -----------------------------
st.subheader("📌 State Performance Analysis")

strengths, weaknesses, latest = get_strengths_weaknesses(kpi_state)

col1, col2 = st.columns(2)

with col1:
    st.markdown("### ✅ Strengths")
    for kpi, val in strengths.items():
        st.write(f"{kpi}: {round(val * 100, 1)}")

with col2:
    st.markdown("### ⚠️ Weaknesses")
    for kpi, val in weaknesses.items():
        st.write(f"{kpi}: {round(val * 100, 1)}")

# -----------------------------
# KPI BREAKDOWN CHART
# -----------------------------
st.subheader("📊 KPI Breakdown (Latest Year)")

kpi_chart = latest.sort_values(ascending=True)

fig3 = px.bar(
    x=kpi_chart.values,
    y=kpi_chart.index,
    orientation='h'
)

st.plotly_chart(fig3, use_container_width=True)

# -----------------------------
# STATE DATA TABLE
# -----------------------------
st.subheader("📋 State Data")

st.dataframe(state_data)