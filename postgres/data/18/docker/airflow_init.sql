-- Do not store real credentials in this file.
-- Set the password in the project .env file instead.
CREATE USER airflow WITH PASSWORD 'change_me_airflow_password';
CREATE DATABASE airflow_db OWNER airflow;
GRANT ALL PRIVILEGES ON DATABASE airflow_db TO airflow;