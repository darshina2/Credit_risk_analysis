CREATE TABLE customers (
    customer_id SERIAL PRIMARY KEY,
    monthly_bill FLOAT,
    monthly_usage FLOAT,
    delay_1 INT,
    delay_2 INT,
    delay_3 INT,
    default INT
);