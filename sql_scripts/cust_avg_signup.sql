-- Step 1: Recalculate the average ignoring placeholders
DECLARE @avgDate DATE;

SELECT @avgDate = DATEADD(
                      DAY,
                      AVG(DATEDIFF(DAY, '1900-01-01', SignupDate)),
                      '1900-01-01'
                  )
FROM customers_noisy
WHERE SignupDate IS NOT NULL
  AND SignupDate <> '2000-01-01';  -- exclude placeholder

-- Step 2: Refresh the imputed column
UPDATE customers_noisy
SET ImputedSignupDate = CASE
                           WHEN SignupDate = '2000-01-01' THEN @avgDate
                           ELSE SignupDate
                        END;