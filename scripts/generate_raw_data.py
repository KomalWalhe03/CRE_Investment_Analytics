import pandas as pd
import numpy as np
import os
from datetime import datetime, timedelta

# Create directory for raw data
os.makedirs('raw_data', exist_ok=True)
np.random.seed(42)

# 1. Markets
markets_data = {
    'market_id': [101, 102, 103, 104],
    'city': ['Dallas', 'Fort Worth', 'Radnor', 'Philadelphia'],
    'state': ['TX', 'TX', 'PA', 'PA'],
    'submarket': ['DFW Airport Industrial', 'North Fort Worth', 'Main Line Office/Ind', 'Philly Navy Yard']
}
df_markets = pd.DataFrame(markets_data)
df_markets.to_csv('raw_data/dim_markets.csv', index=False)

# 2. Properties (with a intentional null & outlier)
properties_data = {
    'property_id': [1, 2, 3, 4, 5, 6, 7, 8],
    'property_name': ['Alpha Logistics Park', 'Beta Distribution Center', 'Radnor Industrial Hub', 'Delaware Valley Facility', 'Metro Warehouse', 'Apex Logistics', 'Titan Hub', 'Inconsist_Prop'],
    'property_type': ['Warehouse', 'Distribution Center', 'Light Industrial', 'Warehouse', 'Distribution Center', 'Warehouse', 'Light Industrial', 'Warehouse'],
    'square_footage': [150000, 250000, 85000, 120000, 300000, np.nan, 180000, -5000], # Notice the NaN and negative outlier
    'year_built': [2015, 2018, 2012, 2020, 2011, 2016, 2022, 2000]
}
df_properties = pd.DataFrame(properties_data)
df_properties.to_csv('raw_data/dim_properties.csv', index=False)

# 3. Tenants
tenants_data = {
    'tenant_id': [501, 502, 503, 504, 505],
    'tenant_name': ['LogiExpress', 'Amazon Logistics', 'FedEx Ground', 'Swift Cargo', 'Global Tradings'],
    'industry': ['Third-Party Logistics', 'E-commerce', 'Courier Services', 'Freight Forwarding', 'Wholesale Distribution']
}
df_tenants = pd.DataFrame(tenants_data)
df_tenants.to_csv('raw_data/dim_tenants.csv', index=False)

# 4. Leases (with an intentional date issue)
leases_data = {
    'lease_id': [1001, 1002, 1003, 1004, 1005, 1006],
    'property_id': [1, 2, 3, 4, 5, 7],
    'tenant_id': [501, 502, 503, 504, 505, 501],
    'lease_start_date': ['2022-01-01', '2021-06-01', '2023-03-15', '2025-01-01', '2020-01-01', '2024-05-01'],
    'lease_end_date': ['2027-01-01', '2026-06-01', '2028-03-15', '2023-12-31', '2025-01-01', None], # Notice the historical end date vs start, and a None
    'monthly_rent': [18750, 35400, 11500, 16000, 42000, 24500],
    'occupied_sq_ft': [150000, 220000, 85000, 120000, 300000, 170000]
}
df_leases = pd.DataFrame(leases_data)
df_leases.to_csv('raw_data/fact_leases.csv', index=False)

# 5. Transactions / Capital Markets Sales
transactions_data = {
    'transaction_id': [9001, 9002, 9003, 9004],
    'property_id': [1, 2, 3, 5],
    'market_id': [101, 102, 103, 101],
    'sale_date': ['2024-03-15', '2025-11-20', '2023-08-05', '2026-02-10'],
    'sale_price': [22500000, 41000000, 12750000, 52000000],
    'buyer_name': ['Blackstone', 'Prologis', 'Rexford Industrial', 'Mapletree'],
    'seller_name': ['Local Developer LLC', 'Rowan Holdings', 'PA Core Properties', 'Texas Industrial Trust']
}
df_transactions = pd.DataFrame(transactions_data)
df_transactions.to_csv('raw_data/fact_transactions.csv', index=False)

print("Step 2 complete: 5 messy raw CSV files generated successfully in the 'raw_data' folder!")