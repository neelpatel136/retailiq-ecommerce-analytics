-- Who are the highest-spending customers using anonymous IDs?
SET search_path=warehouse,analytics,public;
select left(md5(buyer),12) buyer_code,monetary,rank() over(order by monetary desc) position
from customers
order by 2 desc
limit 20;
