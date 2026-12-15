-- Which states generate the most sales?
SET search_path=warehouse,analytics,public;
select state,sum(gmv) sales
from d
group by 1
order by 2 desc;
