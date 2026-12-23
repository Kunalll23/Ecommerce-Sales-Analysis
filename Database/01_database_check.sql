
-- 1. Display all tables
SELECT name
FROM sqlite_master
WHERE type = 'table';

-- 2. Check total orders records
SELECT COUNT(*) AS total_orders
FROM orders;

-- 3. Check people records
SELECT COUNT(*) AS total_people
FROM people;

-- 4. Check returns records
SELECT COUNT(*) AS total_returns
FROM returns;

-- 5. Display first 5 order records
SELECT *
FROM orders
LIMIT 5;

-- 6. Display all order columns
PRAGMA table_info(orders);
