-- Which categories show declining satisfaction?
SET search_path=warehouse,analytics,public;
with a as (select category,month,avg(rating) score,count(rating) n
from (select distinct order_id,category,month,rating
from i) x
join (select month
from m) t using(month)
group by 1,2
having count(rating)>=10) select a.category,a.month,a.score,b.score prior,a.n
from a
join a b on a.category=b.category and (a.month||'-01')::date=(b.month||'-01')::date+interval '1 month'
where a.score<b.score
order by a.month desc,a.score-b.score;
