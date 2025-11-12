CREATE DATABASE IF NOT EXISTS ecommerce_db;
USE ecommerce_db;

CREATE TABLE IF NOT EXISTS customers (
    customer_id INT PRIMARY KEY,
    name VARCHAR(255) NOT NULL,
    email VARCHAR(255) NOT NULL UNIQUE,
    country VARCHAR(10),
    age INT CHECK (age >= 0 AND age <= 120),
    signup_date DATE,
    marketing_opt_in BOOLEAN DEFAULT FALSE
    ) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

CREATE INDEX idx_country ON customers(country);
CREATE INDEX idx_signup_date ON customers(signup_date);
CREATE INDEX idx_marketing ON customers(marketing_opt_in);