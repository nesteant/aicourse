# MLOps Azure Pipeline Project Structure

This folder contains a complete MLOps pipeline implementation using Azure services.

## 📁 Project Structure

```
mlops_azure_pipeline/
├── .env.azure                    # Azure credentials (DO NOT COMMIT!)
├── .env.azure.example           # Template for Azure credentials
├── .gitignore                   # Git ignore file
├── azure_env_setup.py           # Azure configuration loader module
├── mlops_azure_pipeline.ipynb  # Main Jupyter notebook with implementation
├── train.py                     # Standalone training script
├── requirements.txt             # Python dependencies
├── Dockerfile                   # Docker container configuration
├── docker-compose.yml           # Multi-service orchestration
├── run_notebook.sh             # Helper script to run the pipeline
├── titanic_synthetic.csv       # Generated synthetic dataset
├── azure_function/             # Azure Function for model inference
│   ├── __init__.py            # Function implementation
│   └── function.json          # Function configuration
└── mlruns/                     # MLflow experiment tracking data
    └── ...                     # Experiment artifacts and metadata
```

## 🚀 Quick Start

1. **Configure Azure credentials**:
   ```bash
   cp .env.azure.example .env.azure
   # Edit .env.azure with your Azure credentials
   ```

2. **Run the pipeline**:
   ```bash
   ./run_notebook.sh
   ```

3. **Or run with Docker**:
   ```bash
   docker-compose up
   ```

## 📊 Components

- **Data Storage**: Azure Blob Storage
- **Experiment Tracking**: MLflow
- **Model Training**: Scikit-learn RandomForest
- **Containerization**: Docker
- **Serverless Inference**: Azure Functions

## 📈 Results

The trained models achieve ~95% accuracy on the synthetic dataset and are stored in:
- Local MLflow registry
- Azure Blob Storage under `models/` path