-- How many unique customers purchased?
SET search_path=warehouse,analytics,public;
select count(*) buyers
from customers;
