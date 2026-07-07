-- ====================================================================
-- PROJECT: Commercial Real Estate Investment Portfolio Analytics
-- PURPOSE: Database Schema Definition (DDL)
-- ====================================================================

CREATE TABLE dim_markets (
    market_id INT PRIMARY KEY,
    city VARCHAR(100),
    state VARCHAR(50),
    submarket VARCHAR(100)
);

CREATE TABLE dim_properties (
    property_id INT PRIMARY KEY,
    property_name VARCHAR(150),
    property_type VARCHAR(100),
    square_footage DECIMAL(12, 2),
    year_built INT
);

CREATE TABLE dim_tenants (
    tenant_id INT PRIMARY KEY,
    tenant_name VARCHAR(150),
    industry VARCHAR(150)
);

CREATE TABLE fact_leases (
    lease_id INT PRIMARY KEY,
    property_id INT REFERENCES dim_properties(property_id),
    tenant_id INT REFERENCES dim_tenants(tenant_id),
    lease_start_date DATE,
    lease_end_date DATE,
    monthly_rent DECIMAL(12, 2),
    occupied_sq_ft DECIMAL(12, 2)
);

CREATE TABLE fact_transactions (
    transaction_id INT PRIMARY KEY,
    property_id INT REFERENCES dim_properties(property_id),
    market_id INT REFERENCES dim_markets(market_id),
    sale_date DATE,
    sale_price DECIMAL(15, 2),
    buyer_name VARCHAR(150),
    seller_name VARCHAR(150)
);