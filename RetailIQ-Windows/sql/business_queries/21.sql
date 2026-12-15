-- Which products generate the most merchandise value?
SET search_path=warehouse,analytics,public;
select product,gmv
from product_performance
order by gmv desc;
