import logging
import azure.functions as func
import json
import joblib
import numpy as np
from azure.storage.blob import BlobServiceClient
import tempfile
import os

def main(req: func.HttpRequest) -> func.HttpResponse:
    logging.info('Python HTTP trigger function processed a request.')

    try:
        # Отримання даних з запиту
        req_body = req.get_json()
        features = req_body.get('features')
        model_blob_name = req_body.get('model_blob_name', 'models/latest_model.pkl')

        if not features:
            return func.HttpResponse(
                "Please provide 'features' in the request body",
                status_code=400
            )

        # Завантаження моделі з Azure Blob Storage
        connection_string = os.environ['AzureWebJobsStorage']
        blob_service_client = BlobServiceClient.from_connection_string(connection_string)

        container_name = "mlops-data"
        blob_client = blob_service_client.get_blob_client(
            container=container_name, 
            blob=model_blob_name
        )

        # Завантаження моделі у тимчасовий файл
        with tempfile.NamedTemporaryFile(delete=False) as tmp_file:
            blob_data = blob_client.download_blob()
            blob_data.readinto(tmp_file)
            tmp_file_path = tmp_file.name

        # Завантаження моделі
        model = joblib.load(tmp_file_path)
        os.unlink(tmp_file_path)

        # Виконання прогнозу
        features_array = np.array(features).reshape(1, -1)
        prediction = model.predict(features_array)[0]
        prediction_proba = model.predict_proba(features_array)[0].tolist()

        # Формування відповіді
        response = {
            'prediction': int(prediction),
            'prediction_probability': prediction_proba,
            'model_used': model_blob_name
        }

        return func.HttpResponse(
            json.dumps(response),
            mimetype="application/json",
            status_code=200
        )

    except Exception as e:
        logging.error(f"Error: {str(e)}")
        return func.HttpResponse(
            f"Error processing request: {str(e)}",
            status_code=500
        )
