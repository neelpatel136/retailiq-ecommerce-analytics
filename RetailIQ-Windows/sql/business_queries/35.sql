-- Which states have the highest freight charges?
SET search_path=warehouse,analytics,public;
select state,sum(freight) total,avg(freight) per_order
from d
group by 1
order by 2 desc;
