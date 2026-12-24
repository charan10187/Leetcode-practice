# Write your MySQL query statement below
SELECT e.name FROM Employee AS e
JOIN Employee AS m
ON e.id=m.managerID
GROUP BY e.id, e.name
HAVING COUNT(*)>=5;