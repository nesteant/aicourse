"""
Azure Environment Setup Script
This script loads Azure configuration from .env.azure file
"""

import os
from pathlib import Path
from typing import Dict, Optional


def load_azure_env(env_file: str = ".env.azure") -> Dict[str, Optional[str]]:
    """
    Load Azure environment variables from .env file
    
    Args:
        env_file: Path to the environment file
        
    Returns:
        Dictionary with environment variables
    """
    env_vars = {}
    env_path = Path(env_file)
    
    if not env_path.exists():
        print(f"Warning: {env_file} not found. Using default values.")
        return get_default_config()
    
    with open(env_path, 'r') as f:
        for line in f:
            line = line.strip()
            if line and not line.startswith('#'):
                if '=' in line:
                    key, value = line.split('=', 1)
                    env_vars[key.strip()] = value.strip()
                    # Also set as environment variable
                    os.environ[key.strip()] = value.strip()
    
    return env_vars


def get_default_config() -> Dict[str, str]:
    """
    Get default configuration values
    """
    return {
        "AZURE_STORAGE_ACCOUNT_NAME": "your_storage_account_name",
        "AZURE_STORAGE_ACCOUNT_KEY": "your_storage_account_key",
        "AZURE_CONTAINER_NAME": "mlops-data",
        "MLFLOW_TRACKING_URI": "./mlruns",
        "MLFLOW_EXPERIMENT_NAME": "azure-mlops-pipeline",
        "MODEL_REGISTRY_PATH": "models",
        "DATA_PATH": "datasets/titanic.csv"
    }


def get_azure_config() -> Dict[str, Optional[str]]:
    """
    Get Azure configuration, preferring environment variables over .env file
    """
    # Load from .env file first
    config = load_azure_env()
    
    # Override with actual environment variables if they exist
    for key in config:
        env_value = os.getenv(key)
        if env_value:
            config[key] = env_value
    
    return config


def validate_azure_config(config: Dict[str, Optional[str]]) -> bool:
    """
    Validate that required Azure configuration is present
    """
    required_keys = [
        "AZURE_STORAGE_ACCOUNT_NAME",
        "AZURE_STORAGE_ACCOUNT_KEY",
        "AZURE_CONTAINER_NAME"
    ]
    
    missing_keys = []
    for key in required_keys:
        if not config.get(key) or config[key] == f"your_{key.lower()}":
            missing_keys.append(key)
    
    if missing_keys:
        print(f"Error: Missing or invalid configuration for: {', '.join(missing_keys)}")
        print("Please update .env.azure file with your actual Azure credentials")
        return False
    
    return True


def get_connection_string(config: Dict[str, Optional[str]]) -> str:
    """
    Build Azure Storage connection string from configuration
    """
    account_name = config.get("AZURE_STORAGE_ACCOUNT_NAME")
    account_key = config.get("AZURE_STORAGE_ACCOUNT_KEY")
    
    return f"DefaultEndpointsProtocol=https;AccountName={account_name};AccountKey={account_key};EndpointSuffix=core.windows.net"


if __name__ == "__main__":
    # Test the configuration loading
    config = get_azure_config()
    print("Loaded Azure Configuration:")
    for key, value in config.items():
        if "KEY" in key:
            # Mask sensitive information
            masked_value = value[:4] + "..." + value[-4:] if value and len(value) > 8 else "***"
            print(f"{key}: {masked_value}")
        else:
            print(f"{key}: {value}")
    
    if validate_azure_config(config):
        print("\nConfiguration is valid!")
    else:
        print("\nConfiguration is invalid. Please update .env.azure file.")