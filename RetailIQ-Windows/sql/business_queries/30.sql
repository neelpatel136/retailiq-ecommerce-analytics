-- Which products have the highest freight-to-price ratio?
SET search_path=warehouse,analytics,public;
select product,sum(freight)/nullif(sum(price),0) ratio
from i
group by 1
order by 2 desc nulls last;
