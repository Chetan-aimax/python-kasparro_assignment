# App Market and Marketing Performance Analysis Pipeline

## Overview

This project provides a comprehensive Python script for cleaning, unifying, and analyzing mobile app market data. It processes a dataset from the Google Play Store, simulates fetching fresh data from an API, and combines them into a master dataset. Additionally, it analyzes a D2C (Direct-to-Consumer) marketing campaign performance dataset to extract key business insights like Return on Ad Spend (ROAS) and Cost Per Install (CPI).

The entire pipeline is self-contained in a single, runnable Python script.

## Features

- **Data Cleaning**: Robustly parses and cleans messy data columns like 'Installs', 'Size', and 'Price' from the Google Play Store dataset.
- **Data Unification**: Combines the cleaned Kaggle data with simulated, up-to-date API data, intelligently handling duplicates.
- **App Market Insights**: Generates a JSON file and a Markdown report detailing:
  - Top app categories by count.
  - Category performance based on ratings and installs.
- **Marketing Performance Analysis**: Ingests an aggregated marketing dataset to calculate:
  - Overall performance metrics (Total Spend, Revenue, ROAS, CPI).
  - A breakdown of performance by marketing channel.
- **Standalone & Flexible**: The script can run without any input files by generating its own dummy data, or it can process user-provided CSV files.

## How to Run

### Prerequisites

- Python 3.6+
- Pandas library (`pip install pandas`)

### Instructions

1. **Save the Script**: Ensure `kasparro_assignment.py` is saved on your local machine.
2. **Open Terminal**: Navigate to the directory containing the script.
3. **Execute**:

   - **To run with built-in dummy data:**

     ```bash
     python kasparro_assignment.py
     ```
   - **To run with your own Kaggle dataset:**

     ```bash
     python kasparro_assignment.py --kaggle "C:\path\to\your\googleplaystore.csv"
     ```

   *Note: The D2C marketing dataset path is currently hardcoded in the script. To change it, modify the `hardcoded_d2c_path` variable inside the `main()` function.*

## Output

After running, the script will create an `outputs` directory containing:

- `clean_combined.csv`: The unified and cleaned app market dataset.
- `insights.json`: A JSON file with insights from the app market data.
- `report.md`: A human-readable Markdown report summarizing the app market insights.
- `d2c_insights.json`: A JSON file with the marketing performance analysis (ROAS, CPI, etc.).
