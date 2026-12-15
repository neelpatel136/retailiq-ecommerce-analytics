-- How many customers purchased more than once?
SET search_path=warehouse,analytics,public;
select count(*) repeat_buyers
from customers
where frequency>1;
