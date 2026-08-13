CREATE TABLE customers (
    id SERIAL PRIMARY KEY,
    email VARCHAR(255),
    address TEXT,
    avatar VARCHAR(50),
    avg_session_length FLOAT,
    time_on_app FLOAT,
    time_on_website FLOAT,
    membership_length FLOAT,
    yearly_amount_spent FLOAT
);

-- A login-style table to demonstrate authentication bypass (classic SQLi demo)
CREATE TABLE users (
    id SERIAL PRIMARY KEY,
    username VARCHAR(100),
    password VARCHAR(100),
    email VARCHAR(255)
);


SELECT * FROM customers LIMIT 5;


INSERT INTO users (username, password, email)
SELECT 
    split_part(email, '@', 1),
    'pass123',
    email
FROM customers
LIMIT 10;

SELECT * FROM users;

SELECT COUNT(*) FROM customers;



