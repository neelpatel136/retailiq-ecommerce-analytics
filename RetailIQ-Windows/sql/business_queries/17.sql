-- How many customers are new each month?
SET search_path=warehouse,analytics,public;
select to_char(first_day,'YYYY-MM') as month,count(*) new_buyers
from customers
group by 1
order by 1;
