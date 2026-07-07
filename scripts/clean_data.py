import pandas as pd
import numpy as np
import os

# Create directory for processed/cleaned data
os.makedirs('processed_data', exist_ok=True)

print("Starting Python Data Cleaning Pipeline...")

# 1. Clean Properties Table
df_properties = pd.read_csv('raw_data/dim_properties.csv')

# Fix negative square footage by converting it to absolute value
df_properties['square_footage'] = df_properties['square_footage'].apply(lambda x: abs(x) if x < 0 else x)

# Fill missing square footage with the median square footage of the other properties
median_sqft = df_properties['square_footage'].median()
df_properties['square_footage'] = df_properties['square_footage'].fillna(median_sqft)

df_properties.to_csv('processed_data/dim_properties.csv', index=False)
print("✔ dim_properties cleaned and saved to processed_data.")

# 2. Clean Leases Table
df_leases = pd.read_csv('raw_data/fact_leases.csv')

# Convert lease dates to datetime objects for mathematical manipulation
df_leases['lease_start_date'] = pd.to_datetime(df_leases['lease_start_date'])
df_leases['lease_end_date'] = pd.to_datetime(df_leases['lease_end_date'])

# Handle missing lease end dates by automatically adding a standard 5-year term (60 months)
def fill_missing_end_date(row):
    if pd.isnull(row['lease_end_date']):
        return row['lease_start_date'] + pd.DateOffset(years=5)
    return row['lease_end_date']

df_leases['lease_end_date'] = df_leases.apply(fill_missing_end_date, axis=1)

# Format dates back to standard string format YYYY-MM-DD
df_leases['lease_start_date'] = df_leases['lease_start_date'].dt.strftime('%Y-%m-%d')
df_leases['lease_end_date'] = df_leases['lease_end_date'].dt.strftime('%Y-%m-%d')

df_leases.to_csv('processed_data/fact_leases.csv', index=False)
print("✔ fact_leases cleaned and saved to processed_data.")

# 3. Save Remaining Tables (No structural anomalies, just passing them to the clean folder)
df_markets = pd.read_csv('raw_data/dim_markets.csv')
df_markets.to_csv('processed_data/dim_markets.csv', index=False)

df_tenants = pd.read_csv('raw_data/dim_tenants.csv')
df_tenants.to_csv('processed_data/dim_tenants.csv', index=False)

df_transactions = pd.read_csv('raw_data/fact_transactions.csv')
df_transactions.to_csv('processed_data/fact_transactions.csv', index=False)

print("\nStep 3 complete: All pristine datasets saved in the 'processed_data' folder!")