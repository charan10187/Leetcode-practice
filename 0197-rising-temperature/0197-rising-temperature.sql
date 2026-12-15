# Write your MySQL query statement below

SELECT Today.id FROM Weather AS Today
JOIN Weather AS yesterday
ON DATEDIFF(Today.recordDate,yesterday.recordDate)=1
WHERE today.temperature>yesterday.temperature;