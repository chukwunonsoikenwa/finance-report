create USER superset WITH PASSWORD 'superset';
create DATABASE superset_db OWNER superset;
create user example with password 'example';
create DATABASE example_db OWNER example;   
GRANT ALL PRIVILEGES ON DATABASE superset_db TO superset;
GRANT ALL PRIVILEGES ON DATABASE superset_db TO example;