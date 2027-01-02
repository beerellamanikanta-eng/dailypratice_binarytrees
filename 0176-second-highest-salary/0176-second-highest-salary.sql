SELECT
    CASE
        WHEN COUNT(DISTINCT salary) < 2 THEN NULL
        ELSE (
            SELECT TOP 1 salary
            FROM (
                SELECT DISTINCT TOP 2 salary
                FROM Employee
                ORDER BY salary DESC
            ) AS e
            ORDER BY salary ASC
        )
    END AS SecondHighestSalary
FROM Employee;