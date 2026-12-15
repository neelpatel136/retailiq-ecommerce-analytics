-- What percentage of orders arrive late?
SET search_path=warehouse,analytics,public;
select 100*avg(late) late_pct,count(late) eligible
from d;
