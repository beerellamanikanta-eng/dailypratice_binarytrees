/* Write your T-SQL query statement below */
WITH CTE AS
(
    SELECT DISTINCT
        sell_date,
        product
    FROM Activities
)
SELECT
    sell_date,
    COUNT(product) AS num_sold,
    STRING_AGG(product, ',') AS products
FROM CTE
GROUP BY sell_date
ORDER BY sell_date;