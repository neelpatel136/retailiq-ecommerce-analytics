-- What is the monthly cohort retention rate?
SET search_path=warehouse,analytics,public;
with a as (select cohort,month,count(*) buyers
from customer_retention
group by 1,2) select cohort,month,buyers,buyers::numeric/first_value(buyers) over(partition by cohort
order by month) retention
from a
order by 1,2;
