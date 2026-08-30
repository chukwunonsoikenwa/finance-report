-- Do not store real credentials in this file.
-- Set the password in the project .env file instead.
create USER superset WITH PASSWORD 'change_me_superset_password';
create DATABASE superset_db OWNER superset;
create user example with password 'change_me_example_password';
create DATABASE example_db OWNER example;
GRANT ALL PRIVILEGES ON DATABASE superset_db TO superset;
GRANT ALL PRIVILEGES ON DATABASE superset_db TO example: