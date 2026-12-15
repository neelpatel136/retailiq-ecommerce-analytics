-- Which categories show increasing demand?
SET search_path=warehouse,analytics,public;
with x as (select category,month,count(*) n
from i
join (select month
from m) m using(month)
group by 1,2) select a.category,a.month,a.n,b.n prior
from x a
join x b on a.category=b.category and (a.month||'-01')::date=(b.month||'-01')::date+interval '1 month'
where a.n>b.n
order by a.month desc,a.n-b.n desc;
