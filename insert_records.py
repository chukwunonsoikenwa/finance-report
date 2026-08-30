import psycopg2
import os
from api_request import mock_fetch_data, fetch_data
from datetime import datetime, timezone

def connect_to_db():
    # Simulate connecting to a database
    print("Connecting to the database...")
    try:
        conn = psycopg2.connect(
            host=os.getenv("DB_HOST", "localhost"),
            port=os.getenv("DB_PORT", "5434"),
            user=os.getenv("DB_USER", "postgres"),
            password=os.getenv("DB_PASSWORD"),
            database=os.getenv("DB_NAME", "finance_data")
        )
        return conn
        print(conn)
        print("Connected to the database.")

    except psycopg2.Error as e:
        print(f"Failed to connect to the database: {e}")
        raise

def create_table(conn):
    # Simulate creating a table in the database
    print("Creating table...")
    try:
        cursor = conn.cursor()
        cursor.execute('''
            CREATE SCHEMA IF NOT EXISTS dev;
            CREATE TABLE IF NOT EXISTS dev.raw_finance_data (
                id SERIAL PRIMARY KEY,
                symbol VARCHAR(10) NOT NULL,
                current_price NUMERIC(10, 2),
                price_change NUMERIC(10, 2),
                percentage_change NUMERIC(10, 4),
                day_high NUMERIC(10, 2),
                day_low NUMERIC(10, 2),
                opening_price NUMERIC(10, 2),
                previous_closing_price NUMERIC(10, 2),
                quote_time TIMESTAMP
            )
        ''')
        conn.commit()
        print("Table created successfully.")
    except psycopg2.Error as e:
        print(f"Failed to create table: {e}")
        raise

def insert_data(conn, data):
    # Simulate inserting data into the database
    print("Inserting data...")
    try:
        cursor = conn.cursor()
        cursor.execute('''
            INSERT INTO dev.raw_finance_data (
                symbol, current_price, price_change, percentage_change,
                day_high, day_low, opening_price, previous_closing_price,
                quote_time
            )
            VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s)
        ''', (
            'AAPL',
            data['c'],
            data['d'],
            data['dp'],
            data['h'],
            data['l'],
            data['o'],
            data['pc'],
            datetime.fromtimestamp(data['t'], timezone.utc).replace(tzinfo=None),
        ))
        conn.commit()
        print("Data inserted successfully.")
    except psycopg2.Error as e:
        print(f"Failed to insert data: {e}")
        raise

def ingest_data(data):
    conn = None
    try:
        conn = connect_to_db()
        create_table(conn)
        insert_data(conn, data)
    finally:
        if conn:
            conn.close()
            print("Database connection closed.")

def main():
    # Main function to run the script
    conn = None
    try:
        conn = connect_to_db()
        create_table(conn)
        data = fetch_data()
        insert_data(conn, data)
    except Exception as e:
        print(f"An error occurred: {e}")
    finally:
        if conn:
            conn.close()
            print("Database connection closed.")


if __name__ == "__main__":
    main()
