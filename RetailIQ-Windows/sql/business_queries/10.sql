-- What is cumulative merchandise value over time?
SET search_path=warehouse,analytics,public;
select day,sum(gmv) over(order by day) running_total
from daily_sales_summary
order by day desc;
