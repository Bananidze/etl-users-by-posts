import os
import requests
import psycopg2
import logging

logging.basicConfig(level=logging.INFO)

API_URL = os.getenv("API_URL")
DB_HOST = os.getenv("DB_HOST")
DB_NAME = os.getenv("DB_NAME")
DB_USER = os.getenv("DB_USER")
DB_PASSWORD = os.getenv("DB_PASSWORD")

def run_extract():
    logging.info("Начало extract")
    try:
        response = requests.get(API_URL, timeout=10)
        response.raise_for_status()
        posts = response.json()
    except Exception as e:
        logging.error(f"Ошибка при запросе API: {e}")
        return

    try:
        conn = psycopg2.connect(
            host=DB_HOST, dbname=DB_NAME, user=DB_USER, password=DB_PASSWORD
        )
        cur = conn.cursor()
        for post in posts:
            cur.execute("""
                INSERT INTO raw_user_s_by_posts(post_id, user_id, title, body)
                VALUES (%s, %s, %s, %s)
                ON CONFLICT (post_id) DO UPDATE SET
                    title = EXCLUDED.title,
                    body = EXCLUDED.body
            """, (post['id'], post['userId'], post['title'], post['body']))
        conn.commit()
        cur.close()
        conn.close()
        logging.info(f"Extract завершен, обработано {len(posts)} записей")
    except Exception as e:
        logging.error(f"Ошибка при сохранении в БД: {e}")

if __name__ == "__main__":
    run_extract()
