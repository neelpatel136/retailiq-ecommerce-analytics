-- What is monthly sales growth?
SET search_path=warehouse,analytics,public;
select month,gmv,100*(gmv/lag(gmv) over(order by month)-1) growth_pct
from m
order by month;
