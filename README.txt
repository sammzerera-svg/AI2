#Weather Data Summary System

This component reads the finalized weather datasets and generates an automated executive summary report in an Excel (.xlsx) format containing multiple structured sheets.

#Features
* Automated Data Loading: Automatically imports cleaned historical weather data from local CSV storage.
* Numeric Metrics: Computes essential statistical baselines including mean, standard deviation, minimums, and maximum values for metrics like temperature and rainfall.
* Categorical Profiling: Summarizes text-based columns to track unique values and identify the most frequent weather conditions or stations.
* Multi-Tab Export: Consolidates raw data, numeric summaries, and categorical summaries into a single, highly readable Excel workbook.

#Prerequisites
Ensure you have the required analytical libraries installed before running the script:
  pip install pandas openpyxl

#File Outputs
* complete_summary_report.xlsx
  Tab 1: 'All Cleaned Data' (The raw reference data)
  Tab 2: 'Numeric Summary' (Averages, ranges, and variance profiles)
  Tab 3: 'Categorical Summary' (Frequency and unique occurrences of text metrics)

#How To Run
Execute the standalone summary system script from your terminal:
  weather_proccesor.py