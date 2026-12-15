-- What is the average delivery duration?
SET search_path=warehouse,analytics,public;
select avg(days) days,count(days) eligible
from d;
