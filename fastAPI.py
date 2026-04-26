import pickle
import logging
import os
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import Dict, List

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Initialize FastAPI app
app = FastAPI(
    title="Spam Classifier API",
    version="1.0.0",
    description="REST API for spam email classification using Machine Learning"
)

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # In production, specify allowed origins
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Model paths from environment or defaults
MODEL_PATH = os.getenv('MODEL_PATH', 'spam_classifier.pkl')
VECTORIZER_PATH = os.getenv('VECTORIZER_PATH', 'vectorizer.pkl')

# Load the trained model
model = None
vectorizer = None

try:
    with open(MODEL_PATH, 'rb') as f:
        model = pickle.load(f)
    logger.info(f"Model loaded successfully from {MODEL_PATH}")
except FileNotFoundError:
    logger.error(f"Model file not found: {MODEL_PATH}")
except Exception as e:
    logger.error(f"Error loading model: {str(e)}")

# Load the TfidfVectorizer
try:
    with open(VECTORIZER_PATH, 'rb') as f:
        vectorizer = pickle.load(f)
    logger.info(f"Vectorizer loaded successfully from {VECTORIZER_PATH}")
except FileNotFoundError:
    logger.error(f"Vectorizer file not found: {VECTORIZER_PATH}")
except Exception as e:
    logger.error(f" Error loading vectorizer: {str(e)}")


# Define request model
class EmailRequest(BaseModel):
    message: str


# Define response model
class PredictionResponse(BaseModel):
    message: str
    prediction: int
    category: str
    confidence: float


class BatchPredictionRequest(BaseModel):
    messages: List[str]


class HealthResponse(BaseModel):
    status: str
    model_loaded: bool
    vectorizer_loaded: bool


# Health check endpoint
@app.get("/", response_model=HealthResponse)
def read_root() -> HealthResponse:
    """Health check endpoint to verify API and model status"""
    return HealthResponse(
        status="API is running",
        model_loaded=model is not None,
        vectorizer_loaded=vectorizer is not None
    )


@app.get("/health", response_model=HealthResponse)
def health_check() -> HealthResponse:
    """Detailed health check endpoint"""
    return HealthResponse(
        status="API is healthy",
        model_loaded=model is not None,
        vectorizer_loaded=vectorizer is not None
    )


# Prediction endpoint
@app.post("/predict", response_model=PredictionResponse)
def predict(request: EmailRequest) -> PredictionResponse:
    """
    Predict if an email is spam (0) or ham (1)
    
    Args:
        request: EmailRequest containing the message to classify
        
    Returns:
        PredictionResponse with prediction result
        
    Raises:
        HTTPException: If model is not loaded or prediction fails
    """
    if model is None or vectorizer is None:
        logger.error("Model or vectorizer not loaded")
        raise HTTPException(status_code=503, detail="Model or vectorizer not loaded")
    
    if not request.message or not request.message.strip():
        logger.warning("Empty message received")
        raise HTTPException(status_code=400, detail="Message cannot be empty")
    
    try:
        # Transform the input message using the vectorizer
        message_features = vectorizer.transform([request.message])
        
        # Make prediction
        prediction = model.predict(message_features)[0]
        
        # Get confidence score
        prediction_proba = model.predict_proba(message_features)[0]
        confidence = max(prediction_proba)
        
        # Convert to category
        category = "ham" if prediction == 1 else "spam"
        
        logger.info(f"Prediction made: category={category}, confidence={confidence:.2f}")
        
        return PredictionResponse(
            message=request.message,
            prediction=int(prediction),
            category=category,
            confidence=float(confidence)
        )
    
    except Exception as e:
        logger.error(f"Prediction error: {str(e)}")
        raise HTTPException(status_code=500, detail=f"Prediction error: {str(e)}")


# Batch prediction endpoint
@app.post("/predict-batch")
def predict_batch(messages: List[str]) -> List[PredictionResponse]:
    """
    Predict spam/ham for multiple messages
    
    Args:
        messages: List of messages to classify
        
    Returns:
        List of PredictionResponse objects
        
    Raises:
        HTTPException: If messages list is empty or invalid
    """
    if not messages or len(messages) == 0:
        raise HTTPException(status_code=400, detail="Messages list cannot be empty")
    
    if len(messages) > 1000:
        raise HTTPException(status_code=400, detail="Maximum 1000 messages allowed per request")
    
    results = []
    try:
        for message in messages:
            result = predict(EmailRequest(message=message))
            results.append(result)
    except HTTPException as e:
        logger.error(f"Batch prediction error: {str(e)}")
        raise
    except Exception as e:
        logger.error(f"Unexpected error in batch prediction: {str(e)}")
        raise HTTPException(status_code=500, detail="Batch prediction failed")
    
    return results


if __name__ == "__main__":
    import uvicorn
    
    host = os.getenv('API_HOST', '0.0.0.0')
    port = int(os.getenv('API_PORT', 8000))
    
    logger.info(f"🚀 Starting Spam Classifier API on {host}:{port}")
    uvicorn.run(app, host=host, port=port)
