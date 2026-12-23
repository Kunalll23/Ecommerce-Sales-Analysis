
-- 1. Find product categories with total sales greater than 100000
SELECT
    Category,
    SUM(Sales) AS total_sales
FROM orders
GROUP BY Category
HAVING SUM(Sales) > 100000;



-- 2. Classify transactions based on their profit
SELECT
    "Order ID",
    Sales,
    Profit,
    CASE
        WHEN Profit > 100 THEN 'High Profit'
        WHEN Profit > 0 THEN 'Low Profit'
        WHEN Profit = 0 THEN 'No Profit'
        ELSE 'Loss'
    END AS profit_category
FROM orders
LIMIT 20;




-- 3. Combine orders and people tables to calculate region-wise sales by manager
SELECT
    o.Region,
    p."Regional Manager" AS regional_manager,
    SUM(o.Sales) AS total_sales
FROM orders o
INNER JOIN people p
    ON o.Region = p.Region
GROUP BY
    o.Region,
    p."Regional Manager"
ORDER BY total_sales DESC;





-- 4. Combine orders and returns tables to identify returned transactions
SELECT
    COUNT(DISTINCT r."Order ID") AS returned_orders
FROM returns r
INNER JOIN orders o
    ON r."Order ID" = o."Order ID";




-- 5. Classify orders as returned or not returned and calculate their sales
SELECT
    CASE
        WHEN r."Order ID" IS NOT NULL THEN 'Returned'
        ELSE 'Not Returned'
    END AS return_status,
    SUM(o.Sales) AS total_sales
FROM orders o
LEFT JOIN returns r
    ON o."Order ID" = r."Order ID"
GROUP BY return_status;



