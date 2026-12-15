-- What percentage of sales comes from the top 20% of products?
SET search_path=warehouse,analytics,public;
with x as (select gmv,ntile(5) over(order by gmv desc,product) tile
from product_performance) select 100*sum(gmv) filter(where tile=1)/sum(gmv) top_fifth_pct
from x;
