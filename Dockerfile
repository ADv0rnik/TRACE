FROM python:3.12-slim

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1

WORKDIR /app

RUN addgroup --system trace && adduser --system --ingroup trace trace

COPY requirements.txt ./
RUN pip install --no-cache-dir -r requirements.txt

COPY --chown=trace:trace . .
RUN mkdir -p /app/media /app/staticfiles && chown -R trace:trace /app

USER trace
EXPOSE 8000
CMD ["gunicorn", "config.wsgi:application", "--bind", "0.0.0.0:8000"]
