-- Add a brand new surrogate key column and make it the primary key
ALTER TABLE customers_noisy
ADD NewCustomerID INT IDENTITY(1,1);

ALTER TABLE customers_noisy
ADD CONSTRAINT PK_CustomersNoisy PRIMARY KEY (NewCustomerID);