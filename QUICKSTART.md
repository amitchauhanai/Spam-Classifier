# 🚀 Quick Start Guide

Get the Spam Classifier running in 5 minutes!

## Prerequisites

- Python 3.9+ or Docker installed
- Model files: `spam_classifier.pkl` and `vectorizer.pkl` (already included)

---

## Option 1: Quick Start (Recommended for First-Time Users)

### macOS/Linux:
```bash
chmod +x start.sh
./start.sh
```

### Windows:
```bash
start.bat
```

This will automatically:
- Create virtual environment
- Install dependencies
- Start API on http://127.0.0.1:8000
- Start Frontend on http://localhost:8501

---

## Option 2: Manual Setup (5 steps)

### Step 1: Create Virtual Environment
```bash
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
```

### Step 2: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 3: Start API (Terminal 1)
```bash
uvicorn fastAPI:app --reload
```

### Step 4: Start Frontend (Terminal 2)
```bash
streamlit run frontend.py
```

### Step 5: Open Browser
- **Frontend**: http://localhost:8501
- **API Docs**: http://localhost:8000/docs

---

## Option 3: Docker (One Command)

```bash
docker-compose up --build
```

Then visit:
- Frontend: http://localhost:8501
- API: http://localhost:8000

---

## Using the Application

### 1. Single Email Classification
- Go to "🔍 Single Prediction" tab
- Paste email text
- Click "Classify"
- View result with confidence score

### 2. Batch Classification
- Go to "📤 Batch Upload" tab
- Upload CSV file (with "message" column)
- Click "Classify All"
- Download results

### 3. View History
- Go to "📜 History" tab
- See all predictions made in current session
- View statistics

---

## API Usage (Direct)

### Test Single Prediction:
```bash
curl -X POST "http://localhost:8000/predict" \
  -H "Content-Type: application/json" \
  -d '{"message": "Click here to win free money!"}'
```

### Response:
```json
{
  "message": "Click here to win free money!",
  "prediction": 0,
  "category": "spam",
  "confidence": 0.95
}
```

### Interactive Docs:
Visit: http://localhost:8000/docs

---

## Troubleshooting

| Problem | Solution |
|---------|----------|
| Port 8000 in use | `lsof -i :8000 \| grep LISTEN \| awk '{print $2}' \| xargs kill -9` |
| Module not found | Run `pip install -r requirements.txt` |
| Model not found | Ensure `spam_classifier.pkl` and `vectorizer.pkl` exist |
| Connection refused | Ensure API is running before starting frontend |

---

## Next Steps

1. **Customize**: Edit frontend colors/settings in `frontend.py`
2. **Retrain**: Run `Project_spam_classifier.ipynb` notebook
3. **Deploy**: See [DEPLOYMENT.md](DEPLOYMENT.md) for cloud deployment
4. **API Integration**: Use the REST API in your applications

---

## Project Files

| File | Purpose |
|------|---------|
| `fastAPI.py` | REST API backend |
| `frontend.py` | Streamlit web interface |
| `Project_spam_classifier.ipynb` | ML model training |
| `config.py` | Configuration management |
| `requirements.txt` | Python dependencies |
| `Dockerfile` | Container image |
| `docker-compose.yml` | Multi-container orchestration |

---

## Documentation

- **Full Guide**: [README.md](README.md)
- **Deployment**: [DEPLOYMENT.md](DEPLOYMENT.md)
- **API Swagger**: http://localhost:8000/docs

---

## Support

For issues or questions:
1. Check [README.md](README.md) troubleshooting section
2. Review [DEPLOYMENT.md](DEPLOYMENT.md) for deployment issues
3. Check API logs: `http://localhost:8000/health`

---

**Happy classifying! 📧✨**
