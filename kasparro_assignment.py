#!/usr/bin/env python3
"""
Kasparro Applied AI Engineer Assignment - Final Unified and Runnable Script
(MODIFIED to analyze an aggregated D2C marketing performance dataset)

This script performs the following steps:
1.  Cleans and processes a Google Play Store dataset (dummy data is used if none is provided).
2.  (Simulates) fetching additional app data from an API.
3.  Unifies the two data sources into a single, clean dataset.
4.  Analyzes a D2C marketing performance dataset from a hardcoded path.
5.  Generates analytical insights and reports for both datasets.
"""

import os
import json
import argparse
import time
import pandas as pd
import numpy as np
from datetime import datetime

# ==============================================================================
# SECTION 1: DATA GENERATION (for standalone execution)
# ==============================================================================

def generate_dummy_kaggle_data():
    """Creates a small, representative DataFrame in memory if no input file is provided."""
    print("No Kaggle file provided. Generating dummy data for demonstration.")
    data = {
        'App': ['Subway Surfers', 'Candy Crush Saga', 'Netflix', 'Dropbox'],
        'Category': ['GAME', 'GAME', 'ENTERTAINMENT', 'PRODUCTIVITY'],
        'Rating': [4.5, 4.6, 4.4, 4.4],
        'Reviews': ['27722277', '22426677', '8518932', '1863581'],
        'Size': ['75M', '65M', 'Varies with device', '61M'],
        'Installs': ['1,000,000,000+', '500,000,000+', '1,000,000,000+', '500,000,000+'],
        'Type': ['Free', 'Free', 'Free', 'Free'], 'Price': ['0', '0', '0', '0'],
        'Content Rating': ['Everyone 10+', 'Everyone', 'Teen', 'Everyone'],
        'Last Updated': ['July 12, 2018', 'July 5, 2018', 'August 6, 2018', 'August 1, 2018'],
        'Developer': ['Kiloo', 'King', 'Netflix, Inc.', 'Dropbox, Inc.']
    }
    return pd.DataFrame(data)

def generate_dummy_d2c_data():
    """Creates a dummy D2C marketing performance DataFrame in memory, matching the new structure."""
    print("Generating dummy D2C marketing data.")
    data = {
        'campaign_id': ['Campaign_A', 'Campaign_B', 'Campaign_C', 'Campaign_D'],
        'channel': ['Paid Search', 'Social Media', 'SEO', 'Paid Search'],
        'spend_usd': [1000, 1500, 200, 800],
        'impressions': [100000, 250000, 50000, 90000],
        'clicks': [5000, 7500, 4000, 4800],
        'installs': [500, 600, 350, 450],
        'signups': [400, 450, 250, 380],
        'first_purchase': [100, 120, 50, 90],
        'repeat_purchase': [20, 30, 10, 15],
        'revenue_usd': [3000, 4000, 1000, 2500],
    }
    return pd.DataFrame(data)

# ==============================================================================
# SECTION 2: PARSING & CLEANING UTILITIES
# ==============================================================================
def _to_numeric_series(s):
    return pd.to_numeric(s, errors="coerce")
def parse_installs(value):
    if pd.isna(value): return np.nan
    s = str(value).strip().replace(",", "").replace("+", "")
    if s.lower() in {"", "nan", "none", "varies with device"}: return np.nan
    try: return float(s)
    except (ValueError, TypeError): return np.nan
def parse_size(value):
    if pd.isna(value): return np.nan
    s = str(value).strip().lower()
    if s in {"varies with device", "nan", ""}: return np.nan
    try:
        if s.endswith('m'): return float(s[:-1]) * 1_000_000
        if s.endswith('k'): return float(s[:-1]) * 1_000
        return float(s)
    except (ValueError, TypeError): return np.nan
def parse_price(value):
    if pd.isna(value): return 0.0
    s = str(value).strip().lower()
    if s in {'', 'free', 'nan', 'none'}: return 0.0
    s = s.replace('$', '').replace('₹','').replace('€','').replace('£','').replace(',','')
    try: return float(s)
    except (ValueError, TypeError): return 0.0
def clean_dataframe(df):
    df = df.drop_duplicates(subset=['App'], keep='first').reset_index(drop=True)
    df['installs'] = df['Installs'].apply(parse_installs)
    df['size_bytes'] = df['Size'].apply(parse_size)
    df['price_usd'] = df['Price'].apply(parse_price)
    df['last_updated'] = pd.to_datetime(df['Last Updated'], errors='coerce')
    df['name'] = df['App']
    df['category'] = df['Category']
    df['rating'] = _to_numeric_series(df['Rating'])
    df['reviews'] = _to_numeric_series(df['Reviews'])
    df['developer'] = df['Developer']
    df['content_rating'] = df['Content Rating']
    df['rating'].fillna(df['rating'].median(), inplace=True)
    df['reviews'].fillna(0, inplace=True)
    df['installs'].fillna(0, inplace=True)
    out_cols = ['name','category','rating','reviews','installs','price_usd','size_bytes','last_updated','developer','content_rating']
    return df[out_cols].copy()

# ==============================================================================
# SECTION 3: CORE LOGIC FUNCTIONS
# ==============================================================================
def fetch_appstore_data(app_names, limit=10):
    print(f"Simulating API fetch for {limit} apps...")
    results = []
    for name in app_names[:limit]:
        mock_response = {"name": name, "category": "TOOLS", "rating": round(np.random.uniform(3.8, 5.0), 1), "reviews": int(np.random.randint(5000, 2000000)), "installs": int(np.random.choice([500000, 1000000, 5000000])), "price_usd": 0.0, "size_bytes": int(np.random.randint(15, 150)) * 1_000_000, "last_updated": datetime.now().strftime('%Y-%m-%d'), "developer": f"{name.split()[0]} Corp", "content_rating": "Everyone"}
        results.append(mock_response)
        time.sleep(0.05)
    print("API data simulation complete.")
    return results
def unify_schema(kaggle_df, appstore_list):
    if not appstore_list: return kaggle_df
    print("Unifying Kaggle and simulated API datasets...")
    appstore_df = pd.DataFrame(appstore_list)
    appstore_df['last_updated'] = pd.to_datetime(appstore_df['last_updated'], errors='coerce')
    combined_df = pd.concat([kaggle_df, appstore_df[kaggle_df.columns]], ignore_index=True)
    combined_df = combined_df.drop_duplicates(subset=['name'], keep='last').reset_index(drop=True)
    print(f"Unified dataset created with {len(combined_df)} unique apps.")
    return combined_df
def generate_insights(df, output_path):
    print(f"Generating insights and saving to {output_path}...")
    insights = {}
    insights['top_categories_by_count'] = df['category'].value_counts().nlargest(10).to_dict()
    category_stats = df.groupby('category').agg(average_rating=('rating', 'mean'), total_installs=('installs', 'sum')).round(2).sort_values(by='total_installs', ascending=False).head(10)
    insights['category_performance'] = category_stats.to_dict('index')
    insights['correlation_matrix'] = df[['rating', 'reviews', 'installs', 'price_usd', 'size_bytes']].corr().to_dict()
    df['app_type'] = np.where(df['price_usd'] > 0, 'Paid', 'Free')
    insights['free_vs_paid_distribution'] = df['app_type'].value_counts().to_dict()
    with open(output_path, 'w') as f: json.dump(insights, f, indent=4, default=str)
    print("Insights successfully generated.")
    return insights
def generate_report(insights, output_path):
    print(f"Generating Markdown report at {output_path}...")
    with open(output_path, 'w') as f:
        f.write("# App Market Analysis Report\n")
        f.write(f"Report generated on: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n\n")
        f.write("## Top 10 Categories by App Count\n")
        f.write("| Category | Number of Apps |\n|---|---|\n")
        for category, count in insights.get('top_categories_by_count', {}).items():
            f.write(f"| {category} | {count:,} |\n")
        f.write("\n")
        f.write("## Top 10 Category Performance (by Total Installs)\n")
        f.write("| Category | Average Rating | Total Installs |\n|---|---|---|\n")
        for category, stats in insights.get('category_performance', {}).items():
            f.write(f"| {category} | {stats.get('average_rating', 0):.2f} | {int(stats.get('total_installs', 0)):,} |\n")
        f.write("\n")
    print("Report successfully generated.")

def analyze_d2c_performance(df, output_path):
    """Analyzes an aggregated D2C marketing performance dataset."""
    print("Analyzing D2C marketing performance data...")
    numeric_cols = ['spend_usd', 'impressions', 'clicks', 'installs', 'signups', 'first_purchase', 'repeat_purchase', 'revenue_usd']
    for col in numeric_cols:
        if col in df.columns:
            df[col] = pd.to_numeric(df[col], errors='coerce').fillna(0)
    
    totals = df[numeric_cols].sum()
    total_spend = totals['spend_usd']
    total_revenue = totals['revenue_usd']
    overall_roas = total_revenue / total_spend if total_spend > 0 else 0
    overall_cpi = total_spend / totals['installs'] if totals['installs'] > 0 else 0
    overall_performance = {'total_spend_usd': total_spend, 'total_revenue_usd': total_revenue, 'total_installs': totals['installs'], 'overall_roas': round(overall_roas, 2), 'overall_cpi_usd': round(overall_cpi, 2)}
    
    channel_agg = df.groupby('channel')[numeric_cols].sum()
    channel_agg['roas'] = channel_agg['revenue_usd'] / channel_agg['spend_usd'].replace(0, np.nan)
    channel_agg['cpi_usd'] = channel_agg['spend_usd'] / channel_agg['installs'].replace(0, np.nan)
    channel_agg = channel_agg.sort_values(by='roas', ascending=False).round(2)
    
    d2c_insights = {'overall_performance': overall_performance, 'performance_by_channel': channel_agg.to_dict('index')}
    with open(output_path, 'w') as f: json.dump(d2c_insights, f, indent=4, default=str)
    print(f"D2C performance insights saved to {output_path}.")
    return d2c_insights

# ==============================================================================
# SECTION 4: MAIN EXECUTION BLOCK
# ==============================================================================
def main():
    """Main function to orchestrate the entire data processing pipeline."""
    parser = argparse.ArgumentParser(description='Kasparro Applied AI Engineer Assignment - Runnable Script')
    parser.add_argument('--kaggle', help='(Optional) Path to Kaggle dataset CSV. If not provided, dummy data is used.')
    parser.add_argument('--out', default='./outputs', help='Directory for output files.')
    args = parser.parse_args()

    hardcoded_d2c_path = r"C:\Users\cheta\Downloads\Kasparro_Phase5_D2C_Synthetic_Dataset.xlsx - Sheet1.csv"
    os.makedirs(args.out, exist_ok=True)
    
    if args.kaggle and os.path.exists(args.kaggle): raw_kaggle_df = pd.read_csv(args.kaggle)
    else: raw_kaggle_df = generate_dummy_kaggle_data()
    kaggle_df = clean_dataframe(raw_kaggle_df)
    print(f"Kaggle dataset cleaned: {len(kaggle_df)} unique rows processed.")
    
    sample_ids = kaggle_df['name'].dropna().astype(str).unique().tolist()
    appstore_data = fetch_appstore_data(sample_ids, limit=5)
    unified_df = unify_schema(kaggle_df, appstore_data)
    unified_df.to_csv(os.path.join(args.out, 'clean_combined.csv'), index=False)
    print(f"\nUnified dataset saved.")
    
    insights_data = generate_insights(unified_df, os.path.join(args.out, 'insights.json'))
    generate_report(insights_data, os.path.join(args.out, 'report.md'))
    
    d2c_df = None
    if os.path.exists(hardcoded_d2c_path):
        try:
            d2c_df = pd.read_csv(hardcoded_d2c_path)
            print(f"\nSuccessfully loaded D2C dataset from hardcoded path.")
        except Exception as e:
            print(f"\nWarning: Could not read the D2C file at '{hardcoded_d2c_path}'. Error: {e}")
    else:
        print(f"\nWarning: The hardcoded D2C file was not found. Using dummy D2C data for analysis.")
        d2c_df = generate_dummy_d2c_data()
    
    if d2c_df is not None:
        analyze_d2c_performance(d2c_df, os.path.join(args.out, 'd2c_insights.json'))

    print("\nScript finished successfully. All outputs are in the 'outputs' directory.")

if __name__ == '__main__':
    main()