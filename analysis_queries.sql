
SELECT 
    COUNT(DISTINCT order_id) AS total_orders,
    ROUND(SUM(sales), 2) AS total_sales,
    ROUND(SUM(profit), 2) AS total_profit,
    ROUND((SUM(profit) / SUM(sales)) * 100, 2) AS profit_margin_pct,
    ROUND(SUM(sales) / COUNT(DISTINCT order_id), 2) AS avg_order_value
FROM ecommerce_sales;

SELECT 
    category,
    COUNT(order_id) AS total_orders,
    ROUND(SUM(sales), 2) AS total_sales,
    ROUND(SUM(profit), 2) AS total_profit,
    ROUND((SUM(profit) / SUM(sales)) * 100, 2) AS profit_margin_pct
FROM ecommerce_sales
GROUP BY category
ORDER BY total_profit DESC;

SELECT 
    discount,
    COUNT(order_id) AS total_orders,
    ROUND(AVG(profit), 2) AS avg_profit,
    ROUND(SUM(profit), 2) AS total_profit
FROM ecommerce_sales
GROUP BY discount
ORDER BY discount ASC;

SELECT 
    order_month_num,
    order_month,
    ROUND(SUM(sales), 2) AS monthly_sales,
    ROUND(SUM(profit), 2) AS monthly_profit
FROM ecommerce_sales
GROUP BY order_month_num, order_month
ORDER BY order_month_num ASC;

SELECT 
    city,
    state,
    ROUND(SUM(sales), 2) AS total_sales,
    ROUND(SUM(profit), 2) AS total_profit
FROM ecommerce_sales
WHERE city != 'Unknown'
GROUP BY city, state
ORDER BY total_sales DESC
LIMIT 5;

SELECT 
    category,
    sub_category,
    ROUND(SUM(sales), 2) AS total_sales,
    ROUND(SUM(profit), 2) AS total_profit
FROM ecommerce_sales
GROUP BY category, sub_category
HAVING SUM(profit) < 0
ORDER BY total_profit ASC;

SELECT 
    payment_mode,
    COUNT(order_id) AS total_orders,
    ROUND(SUM(sales), 2) AS total_sales
FROM ecommerce_sales
WHERE payment_mode != 'Unknown'
GROUP BY payment_mode
ORDER BY total_orders DESC;

SELECT 
    region,
    ROUND(SUM(sales), 2) AS total_sales,
    RANK() OVER (ORDER BY SUM(sales) DESC) AS sales_rank
FROM ecommerce_sales
GROUP BY region;