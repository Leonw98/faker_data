-- Fix Emails
UPDATE customers_noisy
SET Email = 'unknown@example.com'
WHERE Email IS NULL
   OR LTRIM(RTRIM(Email)) = '';

-- Fix Countries
UPDATE customers_noisy
SET Country = 'Unknown'
WHERE Country IS NULL
   OR LTRIM(RTRIM(Country)) = '';