-- What is the seven-day moving average of sales?
SET search_path=warehouse,analytics,public;
with x as (select day,gmv,avg(gmv) over(order by day rows 6 preceding) rolling,count(*) over(order by day rows 6 preceding) n,lag(day,6) over(order by day) prior
from daily_sales_summary) select day,rolling
from x
where n=7 and day-prior=6
order by day desc;
