-- ====================================================================
-- PROJECT: Commercial Real Estate Investment Portfolio Analytics
-- PURPOSE: Executive Reporting, Data Auditing, & Capital Markets Insights
-- ====================================================================

-- Query 1: Executive Market Overview (Joins & Aggregations)
-- Calculates total transactional volume and average pricing per square foot across submarkets.
SELECT 
    m.city,
    m.state,
    m.submarket,
    COUNT(t.transaction_id) AS total_deals,
    SUM(t.sale_price) AS total_sales_volume,
    AVG(t.sale_price / p.square_footage) AS avg_price_per_sqft
FROM fact_transactions t
JOIN dim_markets m ON t.market_id = m.market_id
JOIN dim_properties p ON t.property_id = p.property_id
GROUP BY m.city, m.state, m.submarket
ORDER BY total_sales_volume DESC;


-- Query 2: Asset Financial Health & Occupancy Auditing (CTEs & Complex Aggregations)
-- Analyzes physical asset metrics to calculate occupancy rates and surface vacancy risks.
WITH PropertyOccupancy AS (
    SELECT 
        p.property_id,
        p.property_name,
        p.square_footage AS total_sqft,
        COALESCE(SUM(l.occupied_sq_ft), 0) AS total_occupied_sqft,
        COALESCE(SUM(l.monthly_rent * 12), 0) AS annualized_rental_income
    FROM dim_properties p
    LEFT JOIN fact_leases l ON p.property_id = l.property_id
    GROUP BY p.property_id, p.property_name, p.square_footage
)
SELECT 
    property_name,
    total_sqft,
    total_occupied_sqft,
    (total_sqft - total_occupied_sqft) AS vacant_sqft,
    ROUND((total_occupied_sqft / total_sqft) * 100, 2) AS occupancy_rate_pct,
    annualized_rental_income
FROM PropertyOccupancy
ORDER BY occupancy_rate_pct DESC;


-- Query 3: Institutional Investor Rankings (Window Functions)
-- Leverages DENSE_RANK() to classify and rank transactional deal sizes without collapsing rows.
SELECT 
    transaction_id,
    buyer_name,
    seller_name,
    sale_price,
    DENSE_RANK() OVER (ORDER BY sale_price DESC) AS deal_size_rank
FROM fact_transactions;