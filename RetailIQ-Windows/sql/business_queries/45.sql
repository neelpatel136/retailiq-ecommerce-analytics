-- What is the average payment value by payment method?
SET search_path=warehouse,analytics,public;
select method,avg(amount) mean_payment
from payments
group by 1
order by 2 desc;
