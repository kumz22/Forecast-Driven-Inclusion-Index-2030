"""
Financial Inclusion Index Calculation & Forecasting System

This script:
1. Loads raw inclusion index data (2018-2024)
2. Calculates weighted inclusion index scores
3. Trains ARIMA models for each state
4. Generates forecasts for 2025-2030
5. Exports combined historical + forecast data

Author: Data Science Team
Date: April 2026
"""

import pandas as pd
import os
import warnings
from statsmodels.tsa.arima.model import ARIMA
from scipy import stats

warnings.filterwarnings('ignore')

print("=" * 60)
print("FINANCIAL INCLUSION INDEX PIPELINE")
print("=" * 60)

# ============================================================================
# STEP 1: LOAD DATA
# ============================================================================
print("\n📂 STEP 1: Loading data...")
df = pd.read_excel("Inclusion data final.xlsx")

# Fix Year column - convert "2018-2019" format to integer year
df['Year'] = df['Year'].str.split('-').str[0].astype(int)

print(f"✓ Loaded data: {df.shape[0]} rows, {df.shape[1]} columns")
print(f"  Years: {df['Year'].min()}-{df['Year'].max()}")
print(f"  States: {df['State'].nunique()}")

# ============================================================================
# STEP 2: DEFINE KPI COLUMNS
# ============================================================================
print("\n📊 STEP 2: Processing KPI indicators...")

kpi_cols = [col for col in df.columns if col not in ["State", "Year"]]
print(f"  Total KPIs: {len(kpi_cols)}")

# These are NEGATIVE indicators - higher values = worse outcomes
negative_cols = [
    "Infant Mortality Rate (IMR)",
    "Dropout Rate (%)",
    "Unemployment Rate (%)",
    "Share of Casual Labour (%)"
]

print(f"  Negative indicators (to be inverted): {len(negative_cols)}")
for idx, col in enumerate(negative_cols, 1):
    if col in kpi_cols:
        print(f"    {idx}. {col}")

# ============================================================================
# STEP 3: NORMALIZE DATA (Min-Max Normalization: 0-1)
# ============================================================================
print("\n📐 STEP 3: Normalizing KPI values...")

df_norm = df.copy()

for col in kpi_cols:
    min_val = df[col].min()
    max_val = df[col].max()
    range_val = max_val - min_val
    
    if range_val == 0:
        # Handle constant columns
        df_norm[col] = 0.5
    else:
        # Min-max normalization: (value - min) / (max - min)
        df_norm[col] = (df[col] - min_val) / range_val

print(f"✓ All KPIs normalized to 0-1 range")

# ============================================================================
# STEP 4: INVERT NEGATIVE KPIs
# ============================================================================
print("\n🔄 STEP 4: Inverting negative indicators...")

for col in negative_cols:
    if col in df_norm.columns:
        # Convert: high negative value → low score (1 - high = low)
        df_norm[col] = 1 - df_norm[col]
        print(f"  ✓ Inverted: {col}")

# ============================================================================
# STEP 5: CREATE FINANCIAL INCLUSION INDEX (0-100 scale)
# ============================================================================
print("\n📊 STEP 5: Calculating Inclusion Index...")

# Average normalized KPIs
df_norm["Inclusion_Index"] = df_norm[kpi_cols].mean(axis=1) * 100

# Summary statistics
print(f"  Index Range: {df_norm['Inclusion_Index'].min():.2f} - {df_norm['Inclusion_Index'].max():.2f}")
print(f"  Mean: {df_norm['Inclusion_Index'].mean():.2f}")
print(f"  Std Dev: {df_norm['Inclusion_Index'].std():.2f}")

# Save base index file
df_norm.to_excel("inclusion_index_output.xlsx", index=False)
print(f"✓ Saved: inclusion_index_output.xlsx")

print("🚀 Saved: inclusion_index_output.xlsx")

# ============================================================================
# STEP 6: OPTIMIZED FORECAST USING BEST ARIMA CONFIGURATIONS
# ============================================================================
print("\n🔮 STEP 6: Generating optimized forecasts...")

# Best ARIMA configurations for each state (from optimization)
best_configs = {
    'Andhra Pradesh': ('ARIMA(1,1,1)', (1,1,1), None),
    'Arunachal Pradesh': ('ARIMA(1,1,1)', (1,1,1), None),
    'Assam': ('ARIMA(1,1,1)', (1,1,1), None),
    'Bihar': ('ARIMA(1,1,1)', (1,1,1), None),
    'Chhattisgarh': ('ARIMA(1,1,2)', (1,1,2), None),
    'Goa': ('ARIMA(2,1,2)', (2,1,2), None),
    'Gujarat': ('ARIMA(1,1,2)', (1,1,2), None),
    'Haryana': ('ARIMA(1,1,2)', (1,1,2), None),
    'Himachal Pradesh': ('ARIMA(2,1,2)', (2,1,2), None),
    'Jharkhand': ('ARIMA(2,1,1)', (2,1,1), None),
    'Karnataka': ('ARIMA(1,1,2)', (1,1,2), None),
    'Kerala': ('ARIMA(1,1,1)', (1,1,1), None),
    'Madhya Pradesh': ('ARIMA(1,1,2)', (1,1,2), None),
    'Maharashtra': ('ARIMA(2,1,2)', (2,1,2), None),
    'Manipur': ('ARIMA(1,1,2)', (1,1,2), None),
    'Meghalaya': ('ARIMA(1,1,2)', (1,1,2), None),
    'Mizoram': ('ARIMA(1,1,2)', (1,1,2), None),
    'Nagaland': ('ARIMA(1,1,2)', (1,1,2), None),
    'Odisha': ('ARIMA(2,1,2)', (2,1,2), None),
    'Punjab': ('ARIMA(2,1,2)', (2,1,2), None),
    'Rajasthan': ('ARIMA(2,1,1)', (2,1,1), None),
    'Sikkim': ('ARIMA(1,1,1)', (1,1,1), None),
    'Tamil Nadu': ('ARIMA(1,1,1)_trend', (1,1,1), 't'),
    'Telangana': ('ARIMA(1,1,1)_trend', (1,1,1), 't'),
    'Tripura': ('ARIMA(1,1,1)_trend', (1,1,1), 't'),
    'Uttar Pradesh': ('ARIMA(1,1,2)', (1,1,2), None),
    'Uttarakhand': ('ARIMA(1,1,1)_trend', (1,1,1), 't'),
    'West Bengal': ('ARIMA(1,1,1)', (1,1,1), None)
}

forecast_data = []
error_states = []

for idx, state in enumerate(df_norm["State"].unique(), 1):

    state_df = df_norm[df_norm["State"] == state].sort_values("Year")
    series = state_df["Inclusion_Index"]

    try:
        # Get best configuration for this state
        config_name, order, trend = best_configs.get(state, ('ARIMA(1,1,1)', (1,1,1), None))

        # Train optimized ARIMA model
        if trend:
            model = ARIMA(series, order=order, trend=trend)
        else:
            model = ARIMA(series, order=order)

        model_fit = model.fit()

        # Generate 6-year forecast
        forecast = model_fit.forecast(steps=6)

        # Ensure forecast stays within reasonable bounds (0-100)
        forecast = forecast.clip(lower=0, upper=100)

        future_years = [2025, 2026, 2027, 2028, 2029, 2030]

        for i in range(6):
            forecast_data.append([
                state,
                future_years[i],
                forecast.iloc[i]
            ])

        print(f"  [{idx:2d}] ✓ {state:20s} | {config_name:15s} | 2024: {series.iloc[-1]:6.2f} → 2030: {forecast.iloc[-1]:6.2f}")

    except Exception as e:
        error_states.append((state, str(e)))
        print(f"  [{idx:2d}] ✗ {state:20s} | Error: {str(e)[:40]}")

if error_states:
    print(f"\n⚠️ Warning: {len(error_states)} state(s) had forecasting issues")

# ============================================================================
# STEP 7: VALIDATE OPTIMIZED FORECAST ACCURACY
# ============================================================================
print("\n🔍 STEP 7: Validating optimized forecast accuracy...")

forecast_df = pd.DataFrame(
    forecast_data,
    columns=["State", "Year", "Inclusion_Index"]
)

print(f"✓ Created {len(forecast_df)} forecast records")
print(f"  Years covered: {forecast_df['Year'].min()}-{forecast_df['Year'].max()}")
print(f"  States: {forecast_df['State'].nunique()}")

# ============================================================================
# STEP 8: COMBINE HISTORICAL + FORECAST DATA
# ============================================================================
print("\n🔗 STEP 8: Combining historical and forecast data...")

final_df = pd.concat([
    df_norm[["State", "Year", "Inclusion_Index"]],
    forecast_df
], ignore_index=True).sort_values(["State", "Year"])

print(f"✓ Combined dataset created")
print(f"  Total records: {len(final_df)}")
print(f"  Year range: {final_df['Year'].min()}-{final_df['Year'].max()}")
print(f"  States: {final_df['State'].nunique()}")

# ============================================================================
# STEP 9: VALIDATE FORECAST ACCURACY
# ============================================================================
print("\n🔍 STEP 9: Validating forecast accuracy...")

validation_results = []
convergence_data = []

for state in df_norm["State"].unique():
    state_df = df_norm[df_norm["State"] == state].sort_values("Year")
    
    if len(state_df) >= 4:  # Need minimum data for validation
        # Split data: use first 80% for training, last 20% for validation
        train_size = int(len(state_df) * 0.8)
        train_data = state_df.iloc[:train_size]
        test_data = state_df.iloc[train_size:]
        
        try:
            # Train model on training data using best configuration
            config_name, order, trend = best_configs.get(state, ('ARIMA(1,1,1)', (1,1,1), None))

            if trend:
                model = ARIMA(train_data["Inclusion_Index"], order=order, trend=trend)
            else:
                model = ARIMA(train_data["Inclusion_Index"], order=order)

            model_fit = model.fit()
            
            # Forecast the test period
            forecast_steps = len(test_data)
            forecast = model_fit.forecast(steps=forecast_steps)
            
            # Calculate MAPE (Mean Absolute Percentage Error)
            actual = test_data["Inclusion_Index"].values
            predicted = forecast.values
            
            # Avoid division by zero
            mask = actual != 0
            if mask.any():
                mape = (abs(actual[mask] - predicted[:len(actual)][mask]) / abs(actual[mask])).mean() * 100
            else:
                mape = 0
            
            validation_results.append({
                "State": state,
                "MAPE": mape,
                "Train_Years": f"{train_data['Year'].min()}-{train_data['Year'].max()}",
                "Test_Years": f"{test_data['Year'].min()}-{test_data['Year'].max()}"
            })
            
        except Exception as e:
            validation_results.append({
                "State": state,
                "MAPE": None,
                "Train_Years": "Error",
                "Test_Years": str(e)[:30]
            })
    
    # Calculate convergence/divergence trend
    if len(state_df) >= 3:
        from scipy import stats
        slope, _, _, _, _ = stats.linregress(state_df["Year"], state_df["Inclusion_Index"])
        
        # Classify trend
        if slope > 0.5:
            trend = "Converging"
            trend_desc = "Strongly Improving"
        elif slope > 0:
            trend = "Converging" 
            trend_desc = "Slowly Improving"
        elif slope > -0.5:
            trend = "Diverging"
            trend_desc = "Slowly Declining"
        else:
            trend = "Diverging"
            trend_desc = "Strongly Declining"
            
        convergence_data.append({
            "State": state,
            "Trend_Slope": slope,
            "Trend": trend,
            "Trend_Description": trend_desc,
            "Current_Score": state_df["Inclusion_Index"].iloc[-1],
            "Historical_Change": state_df["Inclusion_Index"].iloc[-1] - state_df["Inclusion_Index"].iloc[0]
        })

# Save validation results
validation_df = pd.DataFrame(validation_results)
validation_df.to_excel("forecast_validation.xlsx", index=False)

convergence_df = pd.DataFrame(convergence_data)
convergence_df.to_excel("state_convergence.xlsx", index=False)

print(f"✓ Forecast validation completed")
print(f"  Average MAPE: {validation_df['MAPE'].mean():.2f}%")
print(f"✓ Convergence analysis completed")
print(f"  Converging states: {len(convergence_df[convergence_df['Trend'] == 'Converging'])}")
print(f"  Diverging states: {len(convergence_df[convergence_df['Trend'] == 'Diverging'])}")

# ============================================================================
# STEP 10: SAVE OUTPUT
# ============================================================================
print("\n💾 STEP 10: Saving final output...")

final_df.to_excel("final_inclusion_2030.xlsx", index=False)

print(f"✓ Saved: final_inclusion_2030.xlsx")
print(f"\n" + "=" * 60)
print("PIPELINE COMPLETED SUCCESSFULLY ✓")
print("=" * 60)
print(f"\n📁 Output files saved in: {os.getcwd()}")
print(f"\nFiles created:")
print(f"  1. inclusion_index_output.xlsx (2018-2024 indices)")
print(f"  2. final_inclusion_2030.xlsx (2018-2030 historical + forecast)")
print(f"  3. forecast_validation.xlsx (forecast accuracy metrics)")
print(f"  4. state_convergence.xlsx (convergence/divergence analysis)")
print(f"\n📊 Sample forecast data:")
print(final_df[final_df['Year'] >= 2025].head(12).to_string(index=False))