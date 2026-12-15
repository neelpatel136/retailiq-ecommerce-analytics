-- Which sellers have high cancellation rates?
SET search_path=warehouse,analytics,public;
select seller,count(*) linked,100*avg((status='canceled')::int) canceled_pct
from (select distinct order_id,seller
from items) a
join orders using(order_id)
group by 1
having count(*)>=10
order by 3 desc;
