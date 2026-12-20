CREATE DATABASE employee_attrition_db;
USE employee_attrition_db;
SELECT * FROM employee;
SELECT COUNT(*) AS Total_employees
FROM employee;
SELECT COUNT(*) AS Total_Columns
FROM INFORMATION_SCHEMA.COLUMNS
WHERE TABLE_SCHEMA = 'employee_attrition_db'
AND TABLE_NAME = 'employee';
-- 2. Department-wise Attrition Analysis

	SELECT
		Department,
		COUNT(*) AS Total_Employees,

		SUM(CASE
			WHEN Attrition = 'Yes' THEN 1
			ELSE 0
		END) AS Employees_Left,

		ROUND(
			SUM(CASE WHEN Attrition = 'Yes' THEN 1 ELSE 0 END)
			* 100.0 / COUNT(*), 2
		) AS Attrition_Rate

	FROM employee

	GROUP BY Department
	ORDER BY Attrition_Rate DESC;
 USE employee_attrition_db;

-- 1. Overall Employee Attrition Analysis

SELECT
    COUNT(*) AS Total_Employees,

    SUM(CASE
        WHEN Attrition = 'Yes' THEN 1
        ELSE 0
    END) AS Employees_Left,

    SUM(CASE
        WHEN Attrition = 'No' THEN 1
        ELSE 0
    END) AS Employees_Stayed,

    ROUND(
        SUM(CASE WHEN Attrition = 'Yes' THEN 1 ELSE 0 END)
        * 100.0 / COUNT(*), 2
    ) AS Attrition_Rate

FROM employee;
USE employee_attrition_db;

WITH Overtime_Analysis AS (
    SELECT
        OverTime,
        COUNT(*) AS Total_Employees,
        SUM(CASE
            WHEN Attrition = 'Yes' THEN 1
            ELSE 0
        END) AS Employees_Left

    FROM employee
    GROUP BY OverTime
)

SELECT
    OverTime,
    Total_Employees,
    Employees_Left,
    ROUND(
        Employees_Left * 100.0 / Total_Employees, 2
    ) AS Attrition_Rate

FROM Overtime_Analysis
ORDER BY Attrition_Rate DESC;
WITH Department_Analysis AS (
    SELECT
        Department,
        COUNT(*) AS Total_Employees,
        SUM(CASE
            WHEN Attrition = 'Yes' THEN 1
            ELSE 0
        END) AS Employees_Left,

        ROUND(
            SUM(CASE
                WHEN Attrition = 'Yes' THEN 1
                ELSE 0
            END) * 100.0 / COUNT(*), 2
        ) AS Attrition_Rate

    FROM employee
    GROUP BY Department
)

SELECT
    *,
    RANK() OVER (
        ORDER BY Attrition_Rate DESC
    ) AS Department_Rank

FROM Department_Analysis;
WITH JobRole_Analysis AS (
    SELECT
        Department,
        JobRole,
        COUNT(*) AS Total_Employees,

        SUM(CASE
            WHEN Attrition = 'Yes' THEN 1
            ELSE 0
        END) AS Employees_Left,

        ROUND(
            SUM(CASE
                WHEN Attrition = 'Yes' THEN 1
                ELSE 0
            END) * 100.0 / COUNT(*), 2
        ) AS Attrition_Rate

    FROM employee
    GROUP BY Department, JobRole
)

SELECT
    *,
    RANK() OVER (
        PARTITION BY Department
        ORDER BY Attrition_Rate DESC
    ) AS JobRole_Rank

FROM JobRole_Analysis;
WITH JobRole_Analysis AS (
    SELECT
        JobRole,
        COUNT(*) AS Total_Employees,

        SUM(CASE
            WHEN Attrition = 'Yes' THEN 1
            ELSE 0
        END) AS Employees_Left,

        ROUND(
            SUM(CASE
                WHEN Attrition = 'Yes' THEN 1
                ELSE 0
            END) * 100.0 / COUNT(*), 2
        ) AS Attrition_Rate

    FROM employee
    GROUP BY JobRole
)

SELECT *
FROM JobRole_Analysis
ORDER BY Attrition_Rate DESC
LIMIT 5;
SELECT
    CASE
        WHEN MonthlyIncome < (
            SELECT AVG(MonthlyIncome)
            FROM employee
        )
        THEN 'Below Average Salary'
        ELSE 'Average or Above Salary'
    END AS Salary_Group,

    COUNT(*) AS Total_Employees,

    SUM(CASE
        WHEN Attrition = 'Yes' THEN 1
        ELSE 0
    END) AS Employees_Left,

    ROUND(
        SUM(CASE
            WHEN Attrition = 'Yes' THEN 1
            ELSE 0
        END) * 100.0 / COUNT(*), 2
    ) AS Attrition_Rate

FROM employee
GROUP BY Salary_Group;
DESCRIBE employee;
ALTER TABLE employee
CHANGE COLUMN `ï»¿Age` Age INT;
WITH Employee_Risk AS (
    SELECT
        EmployeeNumber,
        Department,
        JobRole,
        OverTime,
        JobSatisfaction,
        Attrition,

        CASE
            WHEN OverTime = 'Yes'
                 AND JobSatisfaction <= 2
            THEN 'High Risk'

            WHEN OverTime = 'Yes'
                 OR JobSatisfaction <= 2
            THEN 'Medium Risk'

            ELSE 'Low Risk'
        END AS Risk_Category

    FROM employee
)

SELECT
    Risk_Category,
    COUNT(*) AS Total_Employees,
    SUM(CASE WHEN Attrition = 'Yes' THEN 1 ELSE 0 END)
        AS Employees_Left,

    ROUND(
        SUM(CASE WHEN Attrition = 'Yes' THEN 1 ELSE 0 END)
        * 100.0 / COUNT(*), 2
    ) AS Attrition_Rate

FROM Employee_Risk
GROUP BY Risk_Category
ORDER BY Attrition_Rate DESC;
