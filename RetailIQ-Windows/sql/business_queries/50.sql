-- How do customer ratings change over time?
SET search_path=warehouse,analytics,public;
select month,avg(r.rating) mean_rating,count(*) reviews
from reviews r
join orders using(order_id)
group by 1
order by 1;
