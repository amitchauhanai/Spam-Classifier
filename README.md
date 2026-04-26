# 📧 Spam Classifier - Complete Project

A full-stack machine learning application to classify emails as spam or legitimate using Logistic Regression with TF-IDF vectorization.

## 🏗️ Project Structure

```
Spam-Classifier/
├── Project_spam_classifier.ipynb    # ML model training notebook
├── fastAPI.py                        # REST API backend
├── frontend.py                       # Streamlit web interface
├── mail_data.csv                     # Training dataset
├── spam_classifier.pkl               # Trained model
├── vectorizer.pkl                    # TF-IDF vectorizer
├── requirements.txt                  # Python dependencies
├── Dockerfile                        # Container configuration
├── docker-compose.yml                # Multi-container setup
└── README.md                         # This file
```

## 🚀 Quick Start

### Option 1: Local Development (Recommended for Development)

#### Prerequisites
- Python 3.9+
- pip or conda

#### Setup

1. **Clone/Navigate to the project:**
   ```bash
   cd Spam-Classifier
   ```

2. **Create virtual environment:**
   ```bash
   python -m venv .venv
   source .venv/bin/activate  # On Windows: .venv\Scripts\activate
   ```

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Ensure model files exist:**
   - Run the Jupyter notebook to generate `spam_classifier.pkl` and `vectorizer.pkl`
   - Or verify they're already in the directory

5. **Start the API server:**
   ```bash
   uvicorn fastAPI:app --reload
   ```
   - API will be available at http://127.0.0.1:8000

6. **In a new terminal, start the Streamlit frontend:**
   ```bash
   source .venv/bin/activate  # Activate virtual environment
   streamlit run frontend.py
   ```
   - Frontend will be available at http://localhost:8501

---

### Option 2: Docker (Recommended for Deployment)

#### Prerequisites
- Docker installed
- Docker Compose installed

#### Setup

1. **Build and run with Docker Compose:**
   ```bash
   docker-compose up --build
   ```

2. **Access the application:**
   - API: http://localhost:8000
   - Frontend: http://localhost:8501
   - API Docs: http://localhost:8000/docs

3. **Stop containers:**
   ```bash
   docker-compose down
   ```

---

## 📱 Using the Application

### 1. Web Interface (Streamlit)

**Single Email Classification:**
- Paste email text in the text area
- Click "Classify"
- View prediction result with confidence score

**Batch Classification:**
- Upload a CSV file with a "message" column
- Click "Classify All"
- Download results as CSV

**View History:**
- See all classifications made in the session
- View statistics and trends

### 2. API Endpoints

**Health Check:**
```bash
curl http://localhost:8000/
```

**Single Prediction:**
```bash
curl -X POST "http://localhost:8000/predict" \
  -H "Content-Type: application/json" \
  -d '{"message": "Click here to win free money!"}'
```

Response:
```json
{
  "message": "Click here to win free money!",
  "prediction": 0,
  "category": "spam",
  "confidence": 0.95
}
```

**Batch Prediction:**
```bash
curl -X POST "http://localhost:8000/predict-batch" \
  -H "Content-Type: application/json" \
  -d '["Hello", "Click here to win!"]'
```

**Interactive API Documentation:**
- Visit http://localhost:8000/docs for Swagger UI
- Visit http://localhost:8000/redoc for ReDoc

---

## 🌐 Deployment Guide

### Heroku Deployment

1. **Install Heroku CLI:**
   ```bash
   brew install heroku/brew/heroku  # macOS
   # or download from https://devcenter.heroku.com/articles/heroku-cli
   ```

2. **Login to Heroku:**
   ```bash
   heroku login
   ```

3. **Create Heroku app:**
   ```bash
   heroku create your-app-name
   ```

4. **Create Procfile:**
   ```
   web: uvicorn fastAPI:app --host 0.0.0.0 --port $PORT
   ```

5. **Deploy:**
   ```bash
   git push heroku main
   ```

### AWS Deployment (Elastic Container Service)

1. **Push image to ECR:**
   ```bash
   aws ecr get-login-password --region us-east-1 | docker login --username AWS --password-stdin YOUR_ACCOUNT.dkr.ecr.us-east-1.amazonaws.com
   docker tag spam-classifier:latest YOUR_ACCOUNT.dkr.ecr.us-east-1.amazonaws.com/spam-classifier:latest
   docker push YOUR_ACCOUNT.dkr.ecr.us-east-1.amazonaws.com/spam-classifier:latest
   ```

2. **Create ECS task definition and service**
3. **Configure load balancer**

### Google Cloud Run Deployment

1. **Build and push image:**
   ```bash
   gcloud builds submit --tag gcr.io/PROJECT-ID/spam-classifier
   ```

2. **Deploy:**
   ```bash
   gcloud run deploy spam-classifier \
     --image gcr.io/PROJECT-ID/spam-classifier \
     --platform managed \
     --region us-central1 \
     --allow-unauthenticated
   ```

### DigitalOcean App Platform

1. **Connect GitHub repository**
2. **Create app from Dockerfile**
3. **Configure environment variables**
4. **Deploy**

---

## 📊 Model Information

- **Algorithm:** Logistic Regression
- **Feature Extraction:** TF-IDF Vectorizer
- **Training Data:** Mail data with spam/ham classification
- **Train/Test Split:** 80/20
- **Performance:**
  - Training Accuracy: ~97%
  - Test Accuracy: ~96%

---

## 🛠️ Development

### Retraining the Model

1. **Open the Jupyter notebook:**
   ```bash
   jupyter notebook Project_spam_classifier.ipynb
   ```

2. **Run all cells** to retrain with the latest data

3. **Update pickle files** (automatically saved in the notebook)

### Environment Variables

Create `.env` file for configuration:
```
API_HOST=0.0.0.0
API_PORT=8000
STREAMLIT_SERVER_PORT=8501
```

---

## 🐛 Troubleshooting

### Port Already in Use

```bash
# Find process using port 8000
lsof -i :8000
# Kill the process
kill -9 <PID>
```

### Module Not Found Error

```bash
# Reinstall dependencies
pip install --upgrade pip
pip install -r requirements.txt
```

### Model/Vectorizer Not Found

- Ensure `spam_classifier.pkl` and `vectorizer.pkl` exist
- Run the Jupyter notebook to generate them
- Check file permissions

### Connection Refused (Streamlit to API)

- Ensure API is running: `uvicorn fastAPI:app --reload`
- Check the API URL in Streamlit sidebar matches your setup
- For Docker, use service name: `http://api:8000`

---

## 📝 API Response Codes

| Code | Meaning |
|------|---------|
| 200 | Success |
| 400 | Bad Request |
| 500 | Server Error |

---

## 🔒 Security Notes

- Keep API keys and sensitive data in `.env` files
- Use HTTPS in production
- Validate user input
- Set up CORS policies appropriately
- Use rate limiting in production

---

## 📦 Production Checklist

- [ ] Use environment variables for configuration
- [ ] Set up logging and monitoring
- [ ] Configure HTTPS/SSL
- [ ] Set up database for request logging
- [ ] Implement authentication if needed
- [ ] Set up CI/CD pipeline
- [ ] Configure auto-scaling
- [ ] Set up alerting and notifications
- [ ] Create backup strategy
- [ ] Document API thoroughly

---

## 📚 Resources

- [FastAPI Documentation](https://fastapi.tiangolo.com/)
- [Streamlit Documentation](https://docs.streamlit.io/)
- [scikit-learn Documentation](https://scikit-learn.org/)
- [Docker Documentation](https://docs.docker.com/)

---

## 📄 License

This project is open source and available for educational purposes.

---

## ✉️ Support

For issues or questions, please create an issue in the repository or contact the development team.

---

**Happy Classifying! 🎯**
