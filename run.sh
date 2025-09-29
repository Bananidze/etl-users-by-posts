#!/bin/bash

echo "[INFO] Сборка образов и запуск контейнеров..."
docker-compose --env-file .env -f docker-compose.yml up --build -d

echo "[INFO] Ждем 10 секунд, чтобы PostgreSQL поднялся..."
sleep 10

echo "[INFO] ETL-контейнер должен уже начать обработку данных."

echo "[INFO] Проверить результат можно так:"
echo "docker exec -it postgres_db psql -U myuser -d mydb -c \"SELECT * FROM top_users_by_posts ORDER BY posts_cnt DESC LIMIT 10;\""
