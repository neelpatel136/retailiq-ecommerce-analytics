-- Which customers have become inactive under a defined rule?
SET search_path=warehouse,analytics,public;
select left(md5(buyer),12) buyer_code,recency
from customers
where recency>365
order by recency desc;
