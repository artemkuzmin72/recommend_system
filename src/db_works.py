from typing import Dict, List

import pandas as pd
import psycopg2

def create_database(params: dict, db_name: str) -> None:
    """
    Create DataBase
    """
    conn = None
    try:
        # Connect
        conn = psycopg2.connect(**params)
        conn.autocommit = True

        # Request
        with conn.cursor() as cur:
            cur.execute(f'DROP DATABASE IF EXISTS {db_name}')
            cur.execute(f'CREATE DATABASE {db_name}') 
        print(f'База "{db_name}" успешно пересоздана!')

    except psycopg2.Error as e:
        print(f'Ошибка при создании БД: {e}')
        raise

    finally:
        if conn:
            conn.close()

def create_tables(conn) -> None:
    """
    Create table 'reviews' in db
    """
    try:
        with conn.cursor() as cur:
            cur.execute(
                """
                CREATE TABLE reviews (
                id BIGINT PRIMARY KEY,
                product_id VARCHAR(50),      
                user_id VARCHAR(50),         
                profile_name VARCHAR(200),   
                helpful_numerator INT,
                helpful_denominator INT,
                score INT,
                review_time TIMESTAMP,
                summary TEXT,
                text TEXT
            )
            """
            )
        conn.commit()
        print("Table 'reviews' created.")

    except psycopg2.Error as e:
        conn.rollback()
        print(f'Error: {e}')
        raise