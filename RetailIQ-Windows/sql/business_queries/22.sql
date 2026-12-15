-- Which product categories sell the most units?
SET search_path=warehouse,analytics,public;
select category,count(*) units
from i
group by 1
order by 2 desc;
