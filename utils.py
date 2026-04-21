"""
Utility Functions for Financial Inclusion Index Dashboard

Common helper functions for data processing, validation, and analysis
"""

import pandas as pd
import os
from typing import List, Tuple, Optional


# ============================================================================
# DATA VALIDATION
# ============================================================================

def validate_input_data(filepath: str) -> Tuple[bool, str]:
    """
    Validate input Excel file for required columns.
    
    Args:
        filepath: Path to Excel file
        
    Returns:
        Tuple of (is_valid, message)
    """
    try:
        df = pd.read_excel(filepath)
        
        # Check required columns
        if "State" not in df.columns:
            return False, "❌ Missing 'State' column"
        if "Year" not in df.columns:
            return False, "❌ Missing 'Year' column"
        
        # Check for data
        if len(df) == 0:
            return False, "❌ Data file is empty"
        
        # Check year range
        years = df["Year"].unique()
        if len(years) < 3:
            return False, "❌ Need at least 3 years of data"
        
        print(f"✓ Valid data file")
        print(f"  States: {df['State'].nunique()}")
        print(f"  Years: {years.min()}-{years.max()}")
        print(f"  Columns: {df.shape[1]}")
        
        return True, "Data file is valid"
        
    except Exception as e:
        return False, f"❌ Error: {str(e)}"


def check_missing_values(filepath: str) -> pd.DataFrame:
    """
    Check for missing values in dataset.
    
    Args:
        filepath: Path to Excel file
        
    Returns:
        DataFrame showing missing value counts
    """
    df = pd.read_excel(filepath)
    missing = df.isnull().sum()
    missing_pct = (missing / len(df) * 100).round(2)
    
    result = pd.DataFrame({
        'Column': df.columns,
        'Missing_Count': missing.values,
        'Missing_%': missing_pct.values
    })
    
    result = result[result['Missing_Count'] > 0].sort_values('Missing_%', ascending=False)
    
    if len(result) == 0:
        print("✓ No missing values found!")
    else:
        print(f"⚠️ Found missing values in {len(result)} columns:")
        print(result.to_string(index=False))
    
    return result


# ============================================================================
# DATA ANALYSIS
# ============================================================================

def get_state_statistics(df: pd.DataFrame, state: str) -> dict:
    """
    Get statistics for a specific state.
    
    Args:
        df: DataFrame with 'State' and 'Inclusion_Index' columns
        state: State name
        
    Returns:
        Dictionary with statistics
    """
    state_data = df[df['State'] == state]['Inclusion_Index']
    
    if len(state_data) == 0:
        return {}
    
    stats = {
        'State': state,
        'Min': state_data.min(),
        'Max': state_data.max(),
        'Mean': state_data.mean(),
        'Std Dev': state_data.std(),
        'Change': state_data.iloc[-1] - state_data.iloc[0]
    }
    
    return stats


def compare_states(df: pd.DataFrame, states: List[str], year: int) -> pd.DataFrame:
    """
    Compare multiple states for a specific year.
    
    Args:
        df: DataFrame with inclusion index
        states: List of state names
        year: Year to compare
        
    Returns:
        DataFrame with comparison
    """
    comparison = df[(df['State'].isin(states)) & (df['Year'] == year)][
        ['State', 'Inclusion_Index']
    ].sort_values('Inclusion_Index', ascending=False)
    
    comparison['Rank'] = range(1, len(comparison) + 1)
    return comparison


def calculate_growth_rate(df: pd.DataFrame, state: str) -> dict:
    """
    Calculate growth rate for a state.
    
    Args:
        df: DataFrame with 'Year' and 'Inclusion_Index'
        state: State name
        
    Returns:
        Dictionary with growth metrics
    """
    state_data = df[df['State'] == state].sort_values('Year')
    
    if len(state_data) < 2:
        return {}
    
    start_val = state_data['Inclusion_Index'].iloc[0]
    end_val = state_data['Inclusion_Index'].iloc[-1]
    
    years = state_data['Year'].iloc[-1] - state_data['Year'].iloc[0]
    
    if years == 0:
        return {}
    
    cagr = ((end_val / start_val) ** (1/years) - 1) * 100
    total_growth = ((end_val - start_val) / start_val) * 100
    
    return {
        'State': state,
        'Start_Year': state_data['Year'].iloc[0],
        'End_Year': state_data['Year'].iloc[-1],
        'Years': years,
        'Start_Value': start_val,
        'End_Value': end_val,
        'Total_Growth_%': total_growth,
        'CAGR_%': cagr
    }


# ============================================================================
# DATA EXPORT
# ============================================================================

def export_to_csv(df: pd.DataFrame, filename: str) -> bool:
    """
    Export DataFrame to CSV file.
    
    Args:
        df: DataFrame to export
        filename: Output filename
        
    Returns:
        True if successful
    """
    try:
        df.to_csv(filename, index=False)
        print(f"✓ Exported to {filename}")
        return True
    except Exception as e:
        print(f"❌ Error: {e}")
        return False


def export_state_report(df: pd.DataFrame, state: str, output_dir: str = "./reports") -> bool:
    """
    Generate and export a report for a specific state.
    
    Args:
        df: DataFrame with inclusion index
        state: State name
        output_dir: Directory to save report
        
    Returns:
        True if successful
    """
    try:
        os.makedirs(output_dir, exist_ok=True)
        
        state_data = df[df['State'] == state]
        
        if len(state_data) == 0:
            print(f"❌ No data found for {state}")
            return False
        
        filename = f"{output_dir}/{state}_report.csv"
        state_data.to_csv(filename, index=False)
        
        print(f"✓ Report saved: {filename}")
        return True
        
    except Exception as e:
        print(f"❌ Error: {e}")
        return False


# ============================================================================
# CLEANUP & MAINTENANCE
# ============================================================================

def clean_output_files() -> bool:
    """
    Clean up generated output files.
    
    Returns:
        True if successful
    """
    try:
        files_to_remove = [
            "inclusion_index_output.xlsx",
            "final_inclusion_2030.xlsx"
        ]
        
        for f in files_to_remove:
            if os.path.exists(f):
                os.remove(f)
                print(f"✓ Removed {f}")
        
        return True
        
    except Exception as e:
        print(f"❌ Error: {e}")
        return False


def get_project_info() -> dict:
    """
    Get information about the project structure.
    
    Returns:
        Dictionary with project info
    """
    info = {
        'Project_Name': 'Financial Inclusion Index Dashboard',
        'Version': '1.0.0',
        'Created': 'April 2026',
        'Python_Files': [],
        'Data_Files': [],
        'Documentation': []
    }
    
    for f in os.listdir('.'):
        if f.endswith('.py'):
            info['Python_Files'].append(f)
        elif f.endswith('.xlsx'):
            info['Data_Files'].append(f)
        elif f.endswith('.md'):
            info['Documentation'].append(f)
    
    return info


# ============================================================================
# DIAGNOSTIC TOOLS
# ============================================================================

def diagnose_system() -> None:
    """
    Run diagnostic checks on the system.
    """
    print("\n" + "=" * 60)
    print("SYSTEM DIAGNOSTICS")
    print("=" * 60)
    
    # Check Python version
    import sys
    print(f"\n✓ Python Version: {sys.version}")
    
    # Check required packages
    required_packages = ['streamlit', 'pandas', 'plotly', 'openpyxl', 'statsmodels']
    print(f"\n✓ Checking packages:")
    
    for pkg in required_packages:
        try:
            __import__(pkg)
            print(f"  ✓ {pkg}")
        except ImportError:
            print(f"  ❌ {pkg} (not installed)")
    
    # Check input data
    print(f"\n✓ Checking data files:")
    if os.path.exists("Inclusion data final.xlsx"):
        print(f"  ✓ Inclusion data final.xlsx")
    else:
        print(f"  ❌ Inclusion data final.xlsx (missing)")
    
    # Check output files
    print(f"\n✓ Generated files:")
    for f in ['inclusion_index_output.xlsx', 'final_inclusion_2030.xlsx']:
        if os.path.exists(f):
            file_size = os.path.getsize(f) / 1024  # KB
            print(f"  ✓ {f} ({file_size:.1f} KB)")
        else:
            print(f"  ⚠️ {f} (not generated yet)")
    
    print(f"\n" + "=" * 60)


# ============================================================================
# MAIN EXECUTION
# ============================================================================

if __name__ == "__main__":
    print("\n📊 Financial Inclusion Index - Utility Functions")
    print("Import this module in your scripts to use these functions\n")
    
    # Example: Run diagnostics
    diagnose_system()
