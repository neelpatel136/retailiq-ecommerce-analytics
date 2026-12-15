-- Which categories receive the lowest review scores?
SET search_path=warehouse,analytics,public;
select category,avg(rating) score,count(rating) rated
from (select distinct order_id,category,rating
from i) s
group by 1
having count(rating)>0
order by 2;
