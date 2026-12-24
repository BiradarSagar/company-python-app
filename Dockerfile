
FROM python:3.12-slim

WORKDIR /app

COPY requirements.txt .
COPY wheelhouse /wheels

RUN pip install --no-cache-dir --no-index --find-links=/wheels -r requirements.txt

COPY . .

EXPOSE 5000

CMD ["python", "app.py"]
