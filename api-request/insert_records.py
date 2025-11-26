from api_request import mock_fetch_date
from loguru import logger
from dotenv import load_dotenv
import os
import psycopg2
load_dotenv()

api_key = os.getenv("api_key")
api_url = "https://api.weatherstack.com/current"
querystring = {"access_key": api_key, "query":"New York"}
headers = {"Accept": "application/json"}



def connect_to_db():
    logger.info("Connecting to the database...")
    try:
        conn = psycopg2.connect(
            dbname= os.getenv("dbname", "weather_db"),
            user= os.getenv("user", "user"),
            password= os.getenv("password", "password"),
            host= os.getenv("host", "localhost"),
            port= os.getenv("port", "5000")
        )
        logger.info(f"Database connection established to {conn}")
        return conn
    except psycopg2.Error as e:
        logger.error(f"Database connection failed: {e}")
        raise


def create_table(conn):
    logger.info("Creating weather_data table if not exists...")
    create_table_query = """
    CREATE SCHEMA IF NOT EXISTS dev;
    CREATE TABLE IF NOT EXISTS dev.raw_weather_data (
        id SERIAL PRIMARY KEY,
        city TEXT,
        temperature FLOAT,
        weather_description TEXT,
        wind_speed FLOAT,
        time TIMESTAMP,inserted_at TIMESTAMP DEFAULT NOW(),
        utc_offset TEXT
    );
    """
    try:
        cursor = conn.cursor()
        cursor.execute(create_table_query)
        conn.commit()
        cursor.close()
        logger.info("Table created or already exists.")
    except psycopg2.Error as e:
        logger.error(f"Failed to create table: {e}")
        raise    

def insert_records(conn, data):
    logger.info("Inserting records into weather_data table...")
    insert_query = """
    INSERT INTO dev.raw_weather_data (city, temperature, weather_description, wind_speed, time, utc_offset)
    VALUES (%s, %s, %s, %s, NOW(), %s);
    """
    try:
        cursor = conn.cursor()
        cursor.execute(insert_query, (
            data['location']['name'],
            data['current']['temperature'],
            data['current']['weather_descriptions'][0],
            data['current']['wind_speed'],
            data['location']['utc_offset']
        ))
        conn.commit()
        cursor.close()
        logger.info("Record inserted successfully.")
    except psycopg2.Error as e:
        logger.error(f"Failed to insert record: {e}")
        raise 


def main():
    try:
        data = mock_fetch_date()
        connection = connect_to_db()
        create_table(connection)
        insert_records(connection, data)
    except Exception as e:
        logger.info(f"An error occurred in main: {e}")
    finally:
        if 'connection' in locals() and connection:
            connection.close()
            logger.info("Database connection closed.")

# if __name__ == "__main__":
#     main()