FROM python:3.9-slim

WORKDIR /app

# Встановлення залежностей
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Копіювання коду та конфігурації
COPY train.py .
COPY azure_env_setup.py .
COPY .env.azure .

# Запуск тренувального скрипту
CMD ["python", "train.py"]
