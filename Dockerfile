FROM python:3.14-slim

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

RUN addgroup --system appgroup && adduser --system --ingroup appgroup appuser

COPY app ./app
COPY run.py .

RUN chown -R appuser:appgroup /app

USER appuser

EXPOSE 5000

# Initialize schema once before gunicorn forks workers to prevent create_all races
CMD ["sh", "-c", "python -c 'from app import create_app; create_app()' && SKIP_DB_CREATE_ALL=1 exec gunicorn --bind 0.0.0.0:5000 --workers 2 --no-control-socket --access-logfile - --error-logfile - run:app"]
