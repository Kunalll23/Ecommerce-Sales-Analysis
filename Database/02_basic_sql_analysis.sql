-- 1. display all order records
select * from orders;

-- 2. display first 10 orders
select * from orders limit 10;

-- 3. find orders with sales greater than 500
select * from orders where sales > 500;

-- 4. find orders with profit greater than 100
select * from orders where profit > 100;

-- 5. display orders from the west region
select * from orders where region = 'West';

-- 6. display products in the technology category
select * from orders where category = 'Technology';

-- 7. display orders with the highest sales
select * from orders 
order by sales desc limit 10;

-- 8. display orders with the lowest profit
select * from orders 
order by profit asc limit 10;