import os
import pandas as pd
import psycopg2
from dotenv import load_dotenv

from src.db_works import create_database, create_tables
from src.data_prepare import df


load_dotenv()
params = {
    'user': os.getenv('DB_USER'),
    'password': os.getenv('DB_PASSWORD'),
    'host': os.getenv('DB_HOST'),
    "port": "5432"
}

db_name = os.getenv('DB_NAME')

create_database(params, db_name)
conn = psycopg2.connect(dbname=db_name, **params)
create_tables(conn)

def insert_data(conn, df):
    with conn.cursor() as cur:
        for idx, row in df.iterrows():
            cur.execute(
                """
                INSERT INTO reviews (id, product_id, user_id, profile_name,
                    helpful_numerator, helpful_denominator, score, review_time, summary, text)
                VALUES (%s,%s,%s,%s,%s,%s,%s,to_timestamp(%s),%s,%s)
                ON CONFLICT (id) DO NOTHING
                """,
                (
                    row['Id'], row['ProductId'], row['UserId'], row['ProfileName'],
                    row['HelpfulnessNumerator'], row['HelpfulnessDenominator'], row['Score'],
                    row['Time'], row['Summary'], row['Text']
                )
            )
    conn.commit()
    print("Данные успешно загружены!")

insert_data(conn, df)
conn.close()