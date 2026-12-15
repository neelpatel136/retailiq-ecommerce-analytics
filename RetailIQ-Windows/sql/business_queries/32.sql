-- Which cities have the most customers?
SET search_path=warehouse,analytics,public;
select state,city,count(distinct buyer) buyers
from d
group by 1,2
order by 3 desc;
