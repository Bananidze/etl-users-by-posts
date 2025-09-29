FROM python:3.12

RUN apt-get update && apt-get install -y cron gcc libpq-dev && rm -rf /var/lib/apt/lists/*

WORKDIR /app

COPY infra/scripts /app

RUN pip install --no-cache-dir psycopg2-binary requests

# Настройка cron
COPY infra/scripts/crontab /etc/cron.d/etl-cron
RUN chmod 0644 /etc/cron.d/etl-cron
RUN crontab /etc/cron.d/etl-cron

# Лог cron
RUN touch /var/log/cron.log

CMD ["cron", "-f"]
