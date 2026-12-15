-- How many orders were placed?
SET search_path=warehouse,analytics,public;
select count(*) placed
from orders;
