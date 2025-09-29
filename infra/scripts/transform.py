import os
import psycopg2
import logging
from datetime import datetime

logging.basicConfig(level=logging.INFO)

DB_HOST = os.getenv("DB_HOST")
DB_NAME = os.getenv("DB_NAME")
DB_USER = os.getenv("DB_USER")
DB_PASSWORD = os.getenv("DB_PASSWORD")

def run_transform():
    logging.info("Начало transform")
    try:
        conn = psycopg2.connect(
            host=DB_HOST, dbname=DB_NAME, user=DB_USER, password=DB_PASSWORD
        )
        cur = conn.cursor()

        cur.execute("""
            CREATE TABLE IF NOT EXISTS top_users_by_posts (
                user_id INT PRIMARY KEY,
                posts_cnt INT,
                calculated_at TIMESTAMP
            )
        """)

        cur.execute("""
            INSERT INTO top_users_by_posts(user_id, posts_cnt, calculated_at)
            SELECT user_id, COUNT(*) as posts_cnt, NOW()
            FROM raw_user_s_by_posts
            GROUP BY user_id
            ON CONFLICT (user_id) DO UPDATE SET
                posts_cnt = EXCLUDED.posts_cnt,
                calculated_at = EXCLUDED.calculated_at
        """)

        conn.commit()
        cur.close()
        conn.close()
        logging.info("Transform завершен")
    except Exception as e:
        logging.error(f"Ошибка transform: {e}")

if __name__ == "__main__":
    run_transform()
