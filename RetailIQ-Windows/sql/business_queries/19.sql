-- Which customers belong to high-value segments?
SET search_path=warehouse,analytics,public;
select left(md5(buyer),12) buyer_code,segment,monetary
from customers
where segment in ('Champions','High value')
order by monetary desc;
