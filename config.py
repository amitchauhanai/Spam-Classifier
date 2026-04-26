# Spam Classifier Configuration

import os
from typing import Optional

class Config:
    """Base configuration"""
    # API Configuration
    API_HOST: str = os.getenv('API_HOST', '0.0.0.0')
    API_PORT: int = int(os.getenv('API_PORT', 8000))
    
    # Model Configuration
    MODEL_PATH: str = os.getenv('MODEL_PATH', 'spam_classifier.pkl')
    VECTORIZER_PATH: str = os.getenv('VECTORIZER_PATH', 'vectorizer.pkl')
    
    # Streamlit Configuration
    STREAMLIT_PORT: int = int(os.getenv('STREAMLIT_SERVER_PORT', 8501))
    STREAMLIT_HOST: str = os.getenv('STREAMLIT_SERVER_ADDRESS', 'localhost')
    
    # Environment
    ENVIRONMENT: str = os.getenv('ENVIRONMENT', 'development')
    DEBUG: bool = os.getenv('DEBUG', 'True').lower() == 'true'
    
    # API Configuration
    API_TITLE: str = "Spam Classifier API"
    API_VERSION: str = "1.0.0"
    API_DESCRIPTION: str = "Machine Learning based email spam classification"
    
    # CORS Configuration
    CORS_ORIGINS: list = ["*"]
    CORS_CREDENTIALS: bool = True
    CORS_METHODS: list = ["*"]
    CORS_HEADERS: list = ["*"]
    
    # Batch Processing
    MAX_BATCH_SIZE: int = 1000
    MAX_MESSAGE_LENGTH: int = 10000
    
    @classmethod
    def log_config(cls) -> None:
        """Log current configuration"""
        print(f"🔧 Configuration Loaded:")
        print(f"   Environment: {cls.ENVIRONMENT}")
        print(f"   Debug: {cls.DEBUG}")
        print(f"   API: {cls.API_HOST}:{cls.API_PORT}")
        print(f"   Model: {cls.MODEL_PATH}")
        print(f"   Vectorizer: {cls.VECTORIZER_PATH}")


class DevelopmentConfig(Config):
    """Development configuration"""
    ENVIRONMENT = "development"
    DEBUG = True
    CORS_ORIGINS = ["*"]


class ProductionConfig(Config):
    """Production configuration"""
    ENVIRONMENT = "production"
    DEBUG = False
    CORS_ORIGINS = os.getenv('CORS_ORIGINS', "http://localhost:8501").split(',')
    MAX_BATCH_SIZE = 100  # Stricter limit in production


class TestingConfig(Config):
    """Testing configuration"""
    ENVIRONMENT = "testing"
    DEBUG = True
    MODEL_PATH = "test_model.pkl"
    VECTORIZER_PATH = "test_vectorizer.pkl"


def get_config() -> Config:
    """Get appropriate configuration based on environment"""
    environment = os.getenv('ENVIRONMENT', 'development').lower()
    
    config_map = {
        'production': ProductionConfig,
        'testing': TestingConfig,
        'development': DevelopmentConfig,
    }
    
    return config_map.get(environment, DevelopmentConfig)


# Get current config
config = get_config()
