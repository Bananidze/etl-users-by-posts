# ETL Project: Топ пользователей по числу постов

## Кратко о проекте

* Получает данные о постах пользователей через API.
* Сохраняет в PostgreSQL в таблицу `raw_user_s_by_posts`.
* Формирует агрегированную витрину `top_users_by_posts` (user_id | posts_cnt | calculated_at).
* Запуск ETL через cron в контейнере.

---

## Быстрый старт (одной командой)

1. Убедитесь, что в корне проекта есть файл `.env`:

```env
API_URL=https://jsonplaceholder.typicode.com/posts
DB_HOST=db
DB_NAME=mydb
DB_USER=myuser
DB_PASSWORD=mypassword
ETL_INTERVAL=5
```

2. Запустите весь проект одной командой:

```bash
./run.sh
```

* Скрипт делает:

  1. Сборку Docker-образов
  2. Запуск контейнеров (PostgreSQL + ETL)
  3. Ждёт 10 секунд для старта БД
  4. Подсказывает команду для проверки результата

---

## Проверка результата

После запуска можно увидеть топ пользователей по количеству постов:

```bash
docker exec -it postgres_db psql -U myuser -d mydb -c "SELECT * FROM top_users_by_posts ORDER BY posts_cnt DESC LIMIT 10;"
```

Пример вывода:

```
 user_id | posts_cnt |      calculated_at      
---------+-----------+------------------------
       5 |        12 | 2025-09-29 22:20:00
       1 |        10 | 2025-09-29 22:20:00
       3 |         8 | 2025-09-29 22:20:00
...
```

---

## Просмотр логов ETL

```bash
docker exec -it etl_service tail -f /var/log/cron.log
```

* Логи показывают, когда выполнялся `extract` и `transform`.
* INFO/ERROR сообщений достаточно для мониторинга.

---

## Примечания

* Cron запускает ETL каждые 1 минуту.
* Скрипты используют `ON CONFLICT`, чтобы не создавать дубликаты при повторных запусках.
* Вся конфигурация через `.env`, без редактирования кода.
