-- Use two rows from analytics.m. Substitute the two month keys for another comparison.
WITH x AS (
 SELECT month,COUNT(*) n,SUM(gmv) sales,AVG(gmv) basket
 FROM analytics.d WHERE month IN ('2018-06','2018-07') GROUP BY month
)
SELECT a.month baseline,b.month comparison,b.sales-a.sales change,
       (b.n-a.n)*a.basket volume_effect,b.n*(b.basket-a.basket) basket_effect
FROM x a JOIN x b ON a.month<b.month;
