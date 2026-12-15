-- What is the typical dispatch-to-delivery duration?
SET search_path=warehouse,analytics,public;
select percentile_cont(.5) within group(order by transit) median_transit_days
from d;
