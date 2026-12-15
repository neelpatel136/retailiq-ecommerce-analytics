-- What is the repeat purchase rate?
SET search_path=warehouse,analytics,public;
select 100*avg((frequency>1)::int) repeat_pct
from customers;
