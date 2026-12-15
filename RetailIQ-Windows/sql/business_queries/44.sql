-- Which payment method is most common?
SET search_path=warehouse,analytics,public;
select method,count(*) payments
from payments
group by 1
order by 2 desc;
