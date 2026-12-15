-- Which day of the week generates the most orders?
SET search_path=warehouse,analytics,public;
select to_char(day,'ID Dy') weekday,count(*) orders
from orders
group by 1
order by 2 desc;
