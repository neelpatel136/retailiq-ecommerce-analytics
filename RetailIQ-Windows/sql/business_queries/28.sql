-- Which products are frequently purchased together?
SET search_path=warehouse,analytics,public;
with u as (select distinct order_id,product
from i), n as (select product,count(*) k
from u
group by 1), pairs as (select a.product p,b.product q,count(*) k
from u a
join u b on a.order_id=b.order_id and a.product<b.product
group by 1,2), t as (select count(*) total
from d) select p,q,pairs.k,pairs.k::numeric/total support,pairs.k::numeric/a.k confidence,pairs.k::numeric*total/(a.k*b.k) lift
from pairs
join n a on p=a.product
join n b on q=b.product cross
join t
where pairs.k>=2
order by pairs.k desc,p,q;
