#!/bin/bash

# Script to run the MLOps Azure Pipeline

echo "Starting MLOps Azure Pipeline..."

# Check if .env.azure exists
if [ ! -f ".env.azure" ]; then
    echo "Error: .env.azure file not found!"
    echo "Please copy .env.azure.example to .env.azure and update with your Azure credentials"
    exit 1
fi

# Install dependencies if needed
echo "Checking dependencies..."
pip install -r requirements.txt

# Start MLflow server in background
echo "Starting MLflow server..."
mlflow server --host 0.0.0.0 --port 5000 &
MLFLOW_PID=$!

# Wait for MLflow to start
sleep 5

# Run the training script
echo "Running training script..."
python train.py

# Optional: Run Jupyter notebook
echo ""
echo "To run the notebook interactively, use:"
echo "jupyter notebook mlops_azure_pipeline.ipynb"

echo ""
echo "MLflow UI is running at http://localhost:5000"
echo "To stop MLflow server, run: kill $MLFLOW_PID"