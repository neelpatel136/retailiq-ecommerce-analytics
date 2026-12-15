-- Which products contribute most to total sales?
SET search_path=warehouse,analytics,public;
select product,100*gmv/sum(gmv) over() share_pct
from product_performance
order by 2 desc;
