-- What is the relationship between delays and review scores?
SET search_path=warehouse,analytics,public;
select late,avg(rating) mean_rating,count(rating) rated
from d
where late is not null
group by 1
order by 1;
