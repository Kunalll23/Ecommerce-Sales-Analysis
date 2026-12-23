
-- 1. Count total transaction rows
SELECT COUNT(*) AS total_records
FROM orders;


-- 2. Count unique orders
SELECT COUNT(DISTINCT "Order ID") AS unique_orders
FROM orders;


-- 3. Calculate total sales
SELECT SUM(Sales) AS total_sales
FROM orders;


-- 4. Calculate total profit
SELECT SUM(Profit) AS total_profit
FROM orders;


-- 5. Calculate average sales
SELECT AVG(Sales) AS average_sales
FROM orders;


-- 6. Find highest sales
SELECT MAX(Sales) AS highest_sales
FROM orders;


-- 7. Find lowest sales
SELECT MIN(Sales) AS lowest_sales
FROM orders;


-- 8. Calculate average discount
SELECT AVG(Discount) AS average_discount
FROM orders;





-- 10. Region-wise Sales and Profit Analysis

SELECT
    Region,
    SUM(Sales) AS total_sales,
    SUM(Profit) AS total_profit
FROM orders
GROUP BY Region
ORDER BY total_sales DESC;


-- 11. Sub-category-wise Sales and Profit Analysis
SELECT
    "Sub-Category",
    SUM(Sales) AS total_sales,
    SUM(Profit) AS total_profit
FROM orders
GROUP BY "Sub-Category"
ORDER BY total_profit DESC;