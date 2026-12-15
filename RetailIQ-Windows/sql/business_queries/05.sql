-- What is year-over-year growth for comparable periods?
SET search_path=warehouse,analytics,public;
select a.month,100*(a.gmv/b.gmv-1) yoy_pct
from m a
join m b on (a.month||'-01')::date=(b.month||'-01')::date+interval '1 year'
order by 1;
