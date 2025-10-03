CREATE DATABASE IF NOT EXISTS data_pipeline;
USE data_pipeline;

CREATE TABLE IF NOT EXISTS transactions (
  transaction_id BIGINT PRIMARY KEY,
  timestamp DATETIME,
  user_id BIGINT,
  amount DOUBLE,
  currency VARCHAR(10),
  category VARCHAR(100)
);
