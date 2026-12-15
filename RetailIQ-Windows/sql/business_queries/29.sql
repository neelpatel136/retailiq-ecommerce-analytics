-- What is the median product price?
SET search_path=warehouse,analytics,public;
select percentile_cont(0.5) within group(order by price) median
from i;
