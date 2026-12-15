-- What percentage of orders are cancelled?
SET search_path=warehouse,analytics,public;
select 100*avg((status='canceled')::int) cancelled_pct
from orders;
