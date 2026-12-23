
-- 1. Find transactions with sales greater than average transaction sales
SELECT
    "Product Name",
    Sales
FROM orders
WHERE Sales > (
    SELECT AVG(Sales)
    FROM orders
)
ORDER BY Sales DESC;




-- 2. Find the top 3 product categories based on total profit
WITH category_profit AS (
    SELECT
        Category,
        SUM(Profit) AS total_profit
    FROM orders
    GROUP BY Category
)

SELECT
    Category,
    total_profit
FROM category_profit
ORDER BY total_profit DESC
LIMIT 3;




-- 3. Rank product categories according to total profit
SELECT
    Category,
    total_profit,
    RANK() OVER (
        ORDER BY total_profit DESC
    ) AS profit_rank
FROM (
    SELECT
        Category,
        SUM(Profit) AS total_profit
    FROM orders
    GROUP BY Category
);




-- 4. Find the top 5 sales transactions in each category
SELECT
    Category,
    "Product Name",
    Sales,
    ROW_NUMBER() OVER (
        PARTITION BY Category
        ORDER BY Sales DESC
    ) AS sales_rank
FROM orders
LIMIT 100;



-- 5. Display the top 5 sales transactions in each category
WITH ranked_sales AS (
    SELECT
        Category,
        "Product Name",
        Sales,
        ROW_NUMBER() OVER (
            PARTITION BY Category
            ORDER BY Sales DESC
        ) AS sales_rank
    FROM orders
)
SELECT *
FROM ranked_sales
WHERE sales_rank <= 5
ORDER BY Category, sales_rank;



