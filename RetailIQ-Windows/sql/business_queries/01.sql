-- What is total delivered merchandise value?
SET search_path=warehouse,analytics,public;
select sum(gmv) delivered_brl
from d;
