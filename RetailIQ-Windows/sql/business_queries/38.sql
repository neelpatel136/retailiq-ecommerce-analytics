-- Which sellers deliver the most orders?
SET search_path=warehouse,analytics,public;
select seller,orders
from seller_performance
order by orders desc;
