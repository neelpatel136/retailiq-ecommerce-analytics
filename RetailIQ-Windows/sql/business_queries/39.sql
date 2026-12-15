-- Which sellers receive the best reviews?
SET search_path=warehouse,analytics,public;
select seller,avg(rating) mean_rating,count(rating) rated
from (select distinct order_id,seller,rating
from i) a
group by 1
having count(rating)>=10
order by 2 desc,3 desc;
