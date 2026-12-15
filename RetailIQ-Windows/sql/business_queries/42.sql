-- Which sellers have the longest processing times?
SET search_path=warehouse,analytics,public;
select seller,avg(processing) avg_days,count(processing) eligible
from (select distinct order_id,seller
from items) a
join d using(order_id)
group by 1
having count(processing)>=10
order by 2 desc;
