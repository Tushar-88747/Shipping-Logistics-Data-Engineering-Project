-- ===========================================
-- Basic Queries
-- Project: Shipping Logistics ETL
-- ===========================================

-- Show all vehicles

SELECT *
FROM Vehicle_Master;


-- Show selected columns

SELECT
    Vehicle_Name,
    Vehicle_Type,
    Vehicle_CBM
FROM Vehicle_Master;


-- Count vehicles

SELECT COUNT(*) AS Total_Vehicles
FROM Vehicle_Master;


-- Average CBM

SELECT AVG(Vehicle_CBM) AS Average_CBM
FROM Vehicle_Master;


-- Largest vehicles

SELECT
    Vehicle_Name,
    Vehicle_CBM
FROM Vehicle_Master
ORDER BY Vehicle_CBM DESC;