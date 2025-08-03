# MLOps Pipeline with Azure

## Опис проекту
Цей проект демонструє побудову MLOps pipeline з використанням Azure Blob Storage для зберігання даних, MLflow для відстеження експериментів та Docker для контейнеризації.

## Компоненти
- **Azure Blob Storage**: Зберігання датасетів та моделей
- **MLflow**: Відстеження експериментів та версіонування моделей
- **Docker**: Контейнеризація тренувального процесу
- **Azure Functions**: Розгортання моделі для інференсу (опціонально)

## Налаштування

### 1. Azure
1. Створіть обліковий запис Azure
2. Створіть Storage Account
3. Отримайте ключі доступу
4. Оновіть `config.json` з вашими даними

### 2. Локальне середовище
```bash
pip install -r requirements.txt
```

### 3. MLflow
Запустіть MLflow сервер:
```bash
mlflow server --host 0.0.0.0 --port 5000
```

## Використання

### Тренування моделі
```bash
python train.py
```

### Docker
```bash
# Збірка обра зу
docker build -t mlops-azure .

# Запуск з docker-compose
docker-compose up
```

### Azure Functions
1. Встановіть Azure Functions Core Tools
2. Розгорніть функцію:
```bash
func azure functionapp publish <FunctionAppName>
```

## Структура проекту
```
.
├── train.py              # Основний тренувальний скрипт
├── config.json           # Конфігурація
├── requirements.txt      # Python залежності
├── Dockerfile           # Docker образ
├── docker-compose.yml   # Docker Compose конфігурація
├── azure_function/      # Azure Function для інференсу
│   ├── __init__.py
│   └── function.json
└── mlruns/             # MLflow артефакти
```

## Безпека
- Не зберігайте ключі доступу в коді
- Використовуйте змінні середовища або Azure Key Vault
- Налаштуйте RBAC для доступу до ресурсів
