-- Which regions experience the longest delivery times?
SET search_path=warehouse,analytics,public;
select state,avg(days) mean_days
from d
group by 1
order by 2 desc nulls last;
