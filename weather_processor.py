"""
Name:Samuel Mzerera Morara
Registration Number: RTI/ICT/24/00659
Date: 2024-06-20

This module contains the WeatherProcessor class, which is responsible for processing weather data. It includes methods for calculating average temperature, humidity, and other weather-related metrics. The class can be extended to include additional processing functionalities as needed.
"""
#Code Starts here
import pandas as pd

df = pd.read_csv("nairobi_weather_2024.csv")
# 1. rows and columns their names and data types
print("Shape:", df.shape)          
print("\nColumns and dtypes:")    
print(df.dtypes)

# 1. first 10 rows
print("\nFirst 10 rows:")          
print(df.head(10))

 # 1. last 5 rows
print("\nLast 5 rows:")           
print(df.tail(5))

# 3. mean, min, max, std for numeric columns
print("\nBasic numeric statistics:")  
print(df.describe())

missing_per_column = df.isnull().sum()
print('Missing Values Per Column:')
print(missing_per_column)





CSV_FILE_NAME = 'nairobi_weather_2024.csv'  # nairobi_weather_2024.csv

COL_DATE = 'datetime'
COL_TEMP = 'temp'
COL_HUMIDITY = 'humidity'
COL_RAINFALL = 'precip'

if COL_TEMP in df.columns:
    df[COL_TEMP] = df[COL_TEMP].fillna(df[COL_TEMP].mean())
    if df[COL_TEMP].mean() > 45:
        df[COL_TEMP] = (df[COL_TEMP] - 32) * 5 / 9
        print('Converted temperature values from Fahrenheit to Celsius.')
if COL_HUMIDITY in df.columns:
    df[COL_HUMIDITY] = df[COL_HUMIDITY].fillna(df[COL_HUMIDITY].mean())
if COL_RAINFALL in df.columns:
    df[COL_RAINFALL] = df[COL_RAINFALL].fillna(0)

# Format the date column and remove failed rows
if COL_DATE in df.columns:
    df[COL_DATE] = pd.to_datetime(df[COL_DATE], errors='coerce')
    df = df.dropna(subset=[COL_DATE])

# Drop exact duplicate rows
df = df.drop_duplicates()

# 4. FEATURE ENGINEERING (Categorize Temp)

def temp_category(temp):
    if temp < 20:
        return 'Cool'
    elif 20 <= temp <= 30:
        return 'Warm'
    else:
        return 'Hot'

if COL_TEMP in df.columns:
    df['temp_category'] = df[COL_TEMP].apply(temp_category)

# Save intermediate clean data to CSV
df.to_csv('cleaned_weather_data.csv', index=False)

print("Data processing complete. Saved 'cleaned_weather_data.csv'.")


#Visualization: monthly trends and category distribution
import matplotlib.pyplot as plt
import matplotlib.dates as mdates
import seaborn as sns

sns.set(style='whitegrid')

def _detect_columns(df):
    date_col = next((c for c in df.columns if 'date' in c.lower()), None)
    temp_col = next((c for c in df.columns if any(k in c.lower() for k in ['temp', 'temperature', 'tavg', 'tmean', 'tmax', 'tmin'])), None)
    rain_col = next((c for c in df.columns if any(k in c.lower() for k in ['rain', 'precip', 'mm', 'rainfall'])), None)
    return date_col, temp_col, rain_col


def _prepare_monthly(df, date_col, temp_col=None, rain_col=None):
    df = df.copy()
    df[date_col] = pd.to_datetime(df[date_col], errors='coerce')
    df = df.dropna(subset=[date_col])
    df['month'] = df[date_col].dt.to_period('M').dt.to_timestamp()
    monthly = {}
    if temp_col and temp_col in df.columns:
        monthly['temp_avg'] = df.groupby('month')[temp_col].mean()
    if rain_col and rain_col in df.columns:
        monthly['rain_total'] = df.groupby('month')[rain_col].sum()
    return df, monthly


def plot_monthly_avg_temp(series, outpath='monthly_temp_trend.png'):
    fig, ax = plt.subplots(figsize=(10, 5))
    ax.plot(series.index, series.values, marker='o', color='tab:orange', label='Monthly average')
    ax.set_title('Monthly Average Temperature')
    ax.set_xlabel('Month')
    ax.set_ylabel(series.name or 'Temperature')
    ax.xaxis.set_major_locator(mdates.AutoDateLocator())
    ax.xaxis.set_major_formatter(mdates.DateFormatter('%Y-%m'))
    plt.xticks(rotation=45)
    ax.legend()
    fig.tight_layout()
    fig.savefig(outpath, dpi=300, bbox_inches='tight')
    plt.close(fig)


def plot_monthly_total_rainfall(series, outpath='monthly_rainfall.png'):
    fig, ax = plt.subplots(figsize=(10, 5))
    ax.bar(series.index, series.values, color='tab:blue', label='Monthly total')
    ax.set_title('Monthly Total Rainfall')
    ax.set_xlabel('Month')
    ax.set_ylabel(series.name or 'Rainfall')
    ax.xaxis.set_major_locator(mdates.AutoDateLocator())
    ax.xaxis.set_major_formatter(mdates.DateFormatter('%Y-%m'))
    plt.xticks(rotation=45)
    ax.legend()
    fig.tight_layout()
    fig.savefig(outpath, dpi=300, bbox_inches='tight')
    plt.close(fig)


def plot_temp_category_pie(df, outpath='temp_distribution.png'):
    counts = df['temp_category'].value_counts()
    fig, ax = plt.subplots(figsize=(6, 6))
    ax.pie(counts.values, labels=counts.index, autopct='%1.1f%%', startangle=90)
    ax.set_title('Temperature Category Distribution')
    ax.legend(title='Category')
    fig.tight_layout()
    fig.savefig(outpath, dpi=300, bbox_inches='tight')
    plt.close(fig)


if __name__ == '__main__':
    # Auto-detect important columns, prepare monthly aggregates, and save plots
    date_col, temp_col, rain_col = _detect_columns(df)
    if not date_col:
        print('No date column detected in the dataset. Cannot build monthly plots.')
    else:
        df_prepared, monthly = _prepare_monthly(df, date_col, temp_col, rain_col)

        if 'temp_avg' in monthly:
            plot_monthly_avg_temp(monthly['temp_avg'], outpath='monthly_temp_trend.png')
            print('Saved monthly_temp_trend.png')
        else:
            print('Temperature column not found; skipping monthly average temperature plot.')

        if 'rain_total' in monthly:
            plot_monthly_total_rainfall(monthly['rain_total'], outpath='monthly_rainfall.png')
            print('Saved monthly_rainfall.png')
        else:
            print('Rainfall column not found; skipping monthly total rainfall plot.')

        if 'temp_category' in df_prepared.columns:
            plot_temp_category_pie(df_prepared, outpath='temp_distribution.png')
            print('Saved temp_distribution.png')
        else:
            print('No temp_category column present; pie chart skipped.')


# Export cleaned dataset and monthly summary to Excel
if COL_DATE not in df.columns:
    raise ValueError(f"Expected date column '{COL_DATE}' not found in cleaned data.")

export_df = df.copy()
export_df[COL_DATE] = pd.to_datetime(export_df[COL_DATE], errors='coerce')
export_df = export_df.dropna(subset=[COL_DATE])
export_df['month'] = export_df[COL_DATE].dt.to_period('M').dt.to_timestamp()

monthly_summary = export_df.groupby('month', observed=True).agg(
    avg_temp=(COL_TEMP, 'mean'),
    avg_humidity=(COL_HUMIDITY, 'mean'),
    total_rainfall=(COL_RAINFALL, 'sum')
).reset_index()

output_excel = 'dataset_output.xlsx'
with pd.ExcelWriter(output_excel, engine='openpyxl') as writer:
    export_df.to_excel(writer, sheet_name='Cleaned Data', index=False)
    monthly_summary.to_excel(writer, sheet_name='Monthly Summary', index=False)

print(f"Export complete: {output_excel} with cleaned dataset and monthly summary sheets.")






