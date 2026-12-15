-- How do installment counts relate to order value?
SET search_path=warehouse,analytics,public;
select installments,avg(gmv) mean_basket,count(*) orders
from (select order_id,max(installments) installments
from payments
group by 1) p
join d using(order_id)
group by 1
order by 1;
