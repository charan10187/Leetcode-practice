# Write your MySQL query statement below

SELECT m.name AS Employee FROM Employee AS e
JOIN Employee m
ON e.id=m.managerid
WHERE e.salary<m.salary;