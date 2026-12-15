-- What is the average time between purchases?
SET search_path=warehouse,analytics,public;
select avg(gap) mean_days
from (select day-lag(day) over(partition by buyer
order by purchased) gap
from d) x;
