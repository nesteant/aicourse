import os
import sys
import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score
import mlflow
import mlflow.sklearn
from azure.storage.blob import BlobServiceClient
import joblib
from datetime import datetime

# Імпорт модуля для завантаження конфігурації
from azure_env_setup import get_azure_config, validate_azure_config, get_connection_string

# Завантаження конфігурації
config = get_azure_config()

# Перевірка конфігурації
if not validate_azure_config(config):
    print("Error: Invalid Azure configuration. Please check .env.azure file")
    sys.exit(1)

# Azure configuration
AZURE_STORAGE_ACCOUNT_NAME = config.get('AZURE_STORAGE_ACCOUNT_NAME')
AZURE_STORAGE_ACCOUNT_KEY = config.get('AZURE_STORAGE_ACCOUNT_KEY')
CONTAINER_NAME = config.get('AZURE_CONTAINER_NAME')

# MLflow configuration
mlflow.set_tracking_uri(os.getenv('MLFLOW_TRACKING_URI', config.get('MLFLOW_TRACKING_URI', 'http://localhost:5000')))
mlflow.set_experiment(config.get('MLFLOW_EXPERIMENT_NAME', 'azure-mlops-pipeline'))

# Функції для роботи з Azure
def get_blob_service_client():
    connection_string = get_connection_string(config)
    return BlobServiceClient.from_connection_string(connection_string)

def read_from_azure_blob(blob_name):
    blob_service_client = get_blob_service_client()
    blob_client = blob_service_client.get_blob_client(container=CONTAINER_NAME, blob=blob_name)
    blob_data = blob_client.download_blob()
    return pd.read_csv(blob_data)

def upload_to_azure_blob(local_file_path, blob_name):
    blob_service_client = get_blob_service_client()
    blob_client = blob_service_client.get_blob_client(container=CONTAINER_NAME, blob=blob_name)
    with open(local_file_path, "rb") as data:
        blob_client.upload_blob(data, overwrite=True)

# Основна функція тренування
def train_model():
    with mlflow.start_run():
        # Читання даних
        blob_name = config.get('DATA_PATH', 'datasets/titanic.csv')
        df = read_from_azure_blob(blob_name)

        # Підготовка даних
        X = df.drop('survived', axis=1)
        y = df['survived']
        X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

        # Параметри моделі
        params = {
            "n_estimators": 100,
            "max_depth": 10,
            "min_samples_split": 5
        }

        # Логування параметрів
        for key, value in params.items():
            mlflow.log_param(key, value)
        mlflow.log_param("data_source", "azure_blob_storage")
        mlflow.log_param("blob_name", blob_name)
        mlflow.log_param("container_name", CONTAINER_NAME)

        # Тренування
        model = RandomForestClassifier(**params, random_state=42)
        model.fit(X_train, y_train)

        # Оцінка
        y_pred = model.predict(X_test)
        metrics = {
            "accuracy": accuracy_score(y_test, y_pred),
            "precision": precision_score(y_test, y_pred),
            "recall": recall_score(y_test, y_pred),
            "f1_score": f1_score(y_test, y_pred)
        }

        # Логування метрик
        for key, value in metrics.items():
            mlflow.log_metric(key, value)

        # Збереження моделі
        mlflow.sklearn.log_model(model, "model")

        # Збереження до Azure
        model_registry_path = config.get('MODEL_REGISTRY_PATH', 'models')
        model_filename = f"{model_registry_path}/model_{datetime.now().strftime('%Y%m%d_%H%M%S')}.pkl"
        joblib.dump(model, "temp_model.pkl")
        upload_to_azure_blob("temp_model.pkl", model_filename)
        os.remove("temp_model.pkl")

        print(f"Training completed. Metrics: {metrics}")
        print(f"Model saved to: {model_filename}")

if __name__ == "__main__":
    train_model()
