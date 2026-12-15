-- What is average purchase frequency?
SET search_path=warehouse,analytics,public;
select avg(frequency) purchases
from customers;
