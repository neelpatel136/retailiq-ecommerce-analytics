-- What is the average delivered order value?
SET search_path=warehouse,analytics,public;
select avg(gmv) aov
from d;
