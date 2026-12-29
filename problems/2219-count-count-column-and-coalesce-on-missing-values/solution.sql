SELECT
    COALESCE(department, 'Unassigned') ,
    COUNT(*) ,
    COUNT(bonus),
    ROUND(AVG(bonus), 2),
    ROUND(AVG(COALESCE(bonus, 0)), 2)
FROM employees
GROUP BY COALESCE(department, 'Unassigned');