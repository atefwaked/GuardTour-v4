FROM python:3.12-slim-bookworm

WORKDIR /app

# Install PostgreSQL 16 client
RUN apt-get update && \
    apt-get install -y wget gnupg ca-certificates && \
    wget -qO- https://www.postgresql.org/media/keys/ACCC4CF8.asc | \
    gpg --dearmor -o /usr/share/keyrings/postgresql.gpg && \
    echo "deb [signed-by=/usr/share/keyrings/postgresql.gpg] http://apt.postgresql.org/pub/repos/apt bookworm-pgdg main" \
    > /etc/apt/sources.list.d/pgdg.list && \
    apt-get update && \
    apt-get install -y postgresql-client-16 && \
    rm -rf /var/lib/apt/lists/*

COPY requirements.txt .

RUN pip install --no-cache-dir -r requirements.txt

# Create non-root user
RUN useradd -u 1000 -m guardtour

COPY app/ .

RUN chown -R guardtour:guardtour /app

USER guardtour

CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]