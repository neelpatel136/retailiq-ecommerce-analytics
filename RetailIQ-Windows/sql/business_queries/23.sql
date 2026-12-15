-- Which categories have the highest average price?
SET search_path=warehouse,analytics,public;
select category,avg(price) unit_price
from i
group by 1
order by 2 desc;
