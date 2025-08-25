-- Total spending by category
SELECT Category, SUM(Amount) as TotalSpent
FROM transactions
GROUP BY Category;

-- Monthly spending trend
SELECT strftime('%Y-%m', Date) as Month, SUM(Amount) as MonthlySpent
FROM transactions
GROUP BY Month;
