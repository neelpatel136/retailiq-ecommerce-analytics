-- What is the average customer review score?
SET search_path=warehouse,analytics,public;
select avg(rating) mean_rating
from reviews;
