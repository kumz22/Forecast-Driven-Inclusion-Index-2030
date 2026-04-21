"""
ARIMA Model Optimization Script
Tests different ARIMA configurations to find the best model for each state
"""

import pandas as pd
import numpy as np
import warnings
from statsmodels.tsa.arima.model import ARIMA
from sklearn.metrics import mean_absolute_percentage_error
import os

warnings.filterwarnings('ignore')

print("=" * 60)
print("ARIMA MODEL OPTIMIZATION")
print("=" * 60)

# Load data
df = pd.read_excel("Inclusion data final.xlsx")
df['Year'] = df['Year'].str.split('-').str[0].astype(int)

# Process data (same as main.py)
kpi_cols = [col for col in df.columns if col not in ["State", "Year"]]
negative_cols = [
    "Infant Mortality Rate (IMR)",
    "Dropout Rate (%)",
    "Unemployment Rate (%)",
    "Share of Casual Labour (%)"
]

df_norm = df.copy()
for col in kpi_cols:
    min_val = df[col].min()
    max_val = df[col].max()
    range_val = max_val - min_val
    if range_val == 0:
        df_norm[col] = 0.5
    else:
        df_norm[col] = (df[col] - min_val) / range_val

for col in negative_cols:
    if col in df_norm.columns:
        df_norm[col] = 1 - df_norm[col]

df_norm["Inclusion_Index"] = df_norm[kpi_cols].mean(axis=1) * 100

# Test different ARIMA configurations
def test_arima_config(series, config_name, order, trend=None):
    """Test ARIMA configuration and return MAPE"""
    try:
        train_size = int(len(series) * 0.8)
        train_data = series[:train_size]
        test_data = series[train_size:]

        if len(train_data) < 3 or len(test_data) == 0:
            return None

        if trend:
            model = ARIMA(train_data, order=order, trend=trend)
        else:
            model = ARIMA(train_data, order=order)

        model_fit = model.fit()

        forecast = model_fit.forecast(steps=len(test_data))
        forecast = np.clip(forecast, 0, 100)

        mape = mean_absolute_percentage_error(test_data, forecast) * 100
        return mape
    except:
        return None

# Test configurations for each state
configs = [
    ('ARIMA(1,1,1)', (1,1,1), None),
    ('ARIMA(2,1,2)', (2,1,2), None),
    ('ARIMA(1,1,1)_trend', (1,1,1), 't'),
    ('ARIMA(2,1,1)', (2,1,1), None),
    ('ARIMA(1,1,2)', (1,1,2), None),
]

results = []

for state in df_norm["State"].unique():
    state_df = df_norm[df_norm["State"] == state].sort_values("Year")
    series = state_df["Inclusion_Index"]

    if len(series) >= 5:  # Need minimum data
        state_results = {"State": state}

        for config_name, order, trend in configs:
            mape = test_arima_config(series, config_name, order, trend)
            state_results[config_name] = mape

        # Find best configuration
        valid_results = {k: v for k, v in state_results.items() if v is not None and k != "State"}
        if valid_results:
            best_config = min(valid_results, key=valid_results.get)
            best_mape = valid_results[best_config]
            state_results["Best_Config"] = best_config
            state_results["Best_MAPE"] = best_mape
        else:
            state_results["Best_Config"] = None
            state_results["Best_MAPE"] = None

        results.append(state_results)
        print(f"✓ {state:20s} | Best: {state_results.get('Best_Config', 'N/A'):15s} | MAPE: {state_results.get('Best_MAPE', 'N/A')}")

# Save results
results_df = pd.DataFrame(results)
results_df.to_excel("arima_optimization_results.xlsx", index=False)

print(f"\n{'='*60}")
print("OPTIMIZATION COMPLETE")
print(f"{'='*60}")

# Summary statistics
valid_results = results_df.dropna(subset=['Best_MAPE'])
if not valid_results.empty:
    print(f"\nBest Overall Configuration: {valid_results['Best_Config'].mode().iloc[0]}")
    print(f"Average Best MAPE: {valid_results['Best_MAPE'].mean():.4f}%")
    print(f"Min Best MAPE: {valid_results['Best_MAPE'].min():.4f}%")
    print(f"Max Best MAPE: {valid_results['Best_MAPE'].max():.4f}%")

    print("\nConfiguration Performance:")
    config_counts = valid_results['Best_Config'].value_counts()
    for config, count in config_counts.items():
        avg_mape = valid_results[valid_results['Best_Config'] == config]['Best_MAPE'].mean()
        print(f"  {config}: {count} states, Avg MAPE: {avg_mape:.4f}%")

print(f"\nResults saved to: arima_optimization_results.xlsx")