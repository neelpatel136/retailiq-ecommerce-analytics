-- What percentage of reviews are negative?
SET search_path=warehouse,analytics,public;
select 100*avg((rating<=2)::int) negative_pct
from reviews;
