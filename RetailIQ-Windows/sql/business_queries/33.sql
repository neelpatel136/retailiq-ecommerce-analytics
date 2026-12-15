-- Which regions have the highest average order value?
SET search_path=warehouse,analytics,public;
select state,avg(gmv) aov
from d
group by 1
order by 2 desc;
