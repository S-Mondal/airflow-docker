import pandas as pd
from pymongo import MongoClient
import os, psycopg2
import mysql.connector
from dotenv import load_dotenv

load_dotenv()
base_path = os.getenv('BASE_PATH')

def run_twitter_etl1():
    client = MongoClient(os.getenv('MONGO_URI'))
    db = client[os.getenv('MONGO_DB')]
    collection = db[os.getenv('MONGO_COLLECTION')]
    cursor = collection.find({})
    list_documents = list(cursor)
    df = pd.DataFrame(list_documents)
    csv_path = os.path.join(base_path, 'output_data.csv')
    df.to_csv(csv_path, index=False) 
    print(f"Data exported successfully to {csv_path}")


def run_twitter_etl2():
    DB_NAME = os.getenv('POSTGRES_DB')
    USER = os.getenv('POSTGRES_USER')
    PASSWORD = os.getenv('POSTGRES_PASS')
    HOST = os.getenv('POSTGRES_HOST')
    PORT = os.getenv('POSTGRES_PORT')

    CSV_FILE_PATH = os.path.join(base_path,"exported_table_psql.csv")
    TABLE_NAME = os.getenv('POSTGRES_TABLE')
    sql_query = f"COPY {TABLE_NAME} TO STDOUT WITH CSV HEADER"

    try:
        conn = psycopg2.connect(dbname=DB_NAME, user=USER, password=PASSWORD, host=HOST, port=PORT)
        cur = conn.cursor()
        
        with open(CSV_FILE_PATH, 'w') as f:
            cur.copy_expert(sql_query, f)

        print(f"Data successfully exported to {os.path.abspath(CSV_FILE_PATH)}")

    except psycopg2.Error as e:
        print(f"Database error: {e}")
    finally:
        if cur:
            cur.close()
        if conn:
            conn.close()


def run_twitter_etl3():
    DB_CONFIG = {
        'host': os.getenv('MYSQL_HOST'),
        'user': os.getenv('MYSQL_USER'),
        'password': os.getenv('MYSQL_PASS'),
        'database': os.getenv('MYSQL_DB')
    }

    TABLE_NAME = os.getenv('MYSQL_TABLE')
    OUTPUT_FILE = os.path.join(base_path,'exported_data_mysql.csv')

    conn = mysql.connector.connect(**DB_CONFIG)
    if not conn.is_connected():
        return
    try:
        query = f"SELECT * FROM {TABLE_NAME}"
        df = pd.read_sql(query, conn)
        df.to_csv(OUTPUT_FILE, index=False, encoding='utf-8')
        print(f"Data successfully exported to {OUTPUT_FILE}")

    except mysql.connector.Error as e:
        print(f"Error connecting to MySQL: {e}")

    finally:
        if conn and conn.is_connected():
            conn.close()

if __name__ == '__main__':
    os.makedirs(base_path, exist_ok=True)
    run_twitter_etl1()
    run_twitter_etl2()
    run_twitter_etl3()