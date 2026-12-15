-- Which month generated the highest sales?
SET search_path=warehouse,analytics,public;
select month,gmv,dense_rank() over(order by gmv desc) position
from m
order by 2 desc
limit 1;
