# Write your MySQL query statement below

select contest_id,round(count(distinct user_id)*100/(Select count(*) from users),2) AS percentage 
from register
group by contest_id
order by percentage desc, contest_id asc;