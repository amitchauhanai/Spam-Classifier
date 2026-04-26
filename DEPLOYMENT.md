# 🚀 Deployment Guide - Spam Classifier

This guide covers deployment of the Spam Classifier to various cloud platforms.

## Table of Contents
1. [Local Development](#local-development)
2. [Docker Setup](#docker-setup)
3. [Heroku](#heroku)
4. [AWS](#aws)
5. [Google Cloud](#google-cloud)
6. [DigitalOcean](#digitalocean)
7. [Azure](#azure)

---

## Local Development

### Prerequisites
- Python 3.9+
- Git

### Setup Steps

```bash
# Clone the repository
cd Spam-Classifier

# Create virtual environment
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Run API
uvicorn fastAPI:app --reload

# In another terminal, run frontend
streamlit run frontend.py
```

**Access:**
- Frontend: http://localhost:8501
- API: http://localhost:8000
- API Docs: http://localhost:8000/docs

---

## Docker Setup

### Prerequisites
- Docker installed
- Docker Compose (optional, for multi-container)

### Single Container Setup

```bash
# Build image
docker build -t spam-classifier:latest .

# Run container
docker run -p 8000:8000 -p 8501:8501 spam-classifier:latest
```

### Multi-Container Setup (Recommended)

```bash
# Development
docker-compose up --build

# Production
docker-compose -f docker-compose.prod.yml up -d
```

**Access:**
- Frontend: http://localhost:8501
- API: http://localhost:8000

---

## Heroku Deployment

### Prerequisites
- Heroku account
- Heroku CLI installed

### Deployment Steps

1. **Create Procfile:**
```
web: uvicorn fastAPI:app --host 0.0.0.0 --port $PORT
worker: streamlit run frontend.py --server.port $PORT --server.address 0.0.0.0
```

2. **Create Heroku app:**
```bash
heroku login
heroku create your-app-name
```

3. **Add buildpack for Python:**
```bash
heroku buildpacks:set heroku/python
```

4. **Deploy:**
```bash
git push heroku main
```

5. **View logs:**
```bash
heroku logs --tail
```

**Note:** Heroku free tier is limited. Consider using paid dynos for production.

---

## AWS Deployment

### Option 1: Elastic Container Service (ECS)

1. **Create ECR Repository:**
```bash
aws ecr create-repository --repository-name spam-classifier
```

2. **Build and Push Image:**
```bash
aws ecr get-login-password --region us-east-1 | docker login --username AWS --password-stdin YOUR_ACCOUNT.dkr.ecr.us-east-1.amazonaws.com
docker tag spam-classifier:latest YOUR_ACCOUNT.dkr.ecr.us-east-1.amazonaws.com/spam-classifier:latest
docker push YOUR_ACCOUNT.dkr.ecr.us-east-1.amazonaws.com/spam-classifier:latest
```

3. **Create ECS Task Definition** (JSON):
```json
{
  "family": "spam-classifier",
  "networkMode": "awsvpc",
  "requiresCompatibilities": ["FARGATE"],
  "cpu": "256",
  "memory": "512",
  "containerDefinitions": [
    {
      "name": "api",
      "image": "YOUR_ACCOUNT.dkr.ecr.us-east-1.amazonaws.com/spam-classifier:latest",
      "portMappings": [
        {"containerPort": 8000}
      ],
      "command": ["uvicorn", "fastAPI:app", "--host", "0.0.0.0", "--port", "8000"]
    }
  ]
}
```

4. **Create ECS Service and Load Balancer**

### Option 2: Elastic Beanstalk

```bash
# Install EB CLI
pip install awsebcli

# Initialize
eb init -p docker spam-classifier

# Create environment
eb create spam-classifier-env

# Deploy
eb deploy

# Open application
eb open
```

---

## Google Cloud Deployment

### Cloud Run (Recommended - Serverless)

1. **Authenticate:**
```bash
gcloud auth login
gcloud config set project PROJECT_ID
```

2. **Build and Deploy:**
```bash
gcloud run deploy spam-classifier \
  --source . \
  --platform managed \
  --region us-central1 \
  --memory 512Mi \
  --timeout 3600 \
  --allow-unauthenticated
```

3. **View deployment:**
```bash
gcloud run services list
```

### Compute Engine (Virtual Machine)

1. **Create VM Instance:**
```bash
gcloud compute instances create spam-classifier \
  --image-family ubuntu-2004-lts \
  --image-project ubuntu-os-cloud \
  --machine-type e2-medium \
  --zone us-central1-a
```

2. **SSH into instance:**
```bash
gcloud compute ssh spam-classifier --zone us-central1-a
```

3. **Install and run:**
```bash
# Install Docker
curl -fsSL https://get.docker.com -o get-docker.sh
sh get-docker.sh

# Clone and run
git clone your-repo
cd Spam-Classifier
docker-compose up -d
```

---

## DigitalOcean Deployment

### Using App Platform (Recommended)

1. **Push code to GitHub**

2. **In DigitalOcean Dashboard:**
   - Click "Create" → "App"
   - Select your GitHub repository
   - Configure build settings
   - Add environment variables

3. **Deployment Options:**
   - Choose Python buildpack
   - Or use Dockerfile

### Using Droplet

1. **Create Droplet:**
   - Select Ubuntu 20.04
   - Choose appropriate size (at least $5/month)
   - Add SSH key

2. **SSH and Setup:**
```bash
ssh root@your_droplet_ip

# Update system
apt update && apt upgrade -y

# Install Docker
curl -fsSL https://get.docker.com -o get-docker.sh
sh get-docker.sh

# Clone and deploy
git clone your-repo
cd Spam-Classifier
docker-compose -f docker-compose.prod.yml up -d

# Setup Nginx reverse proxy
apt install nginx -y
# Configure Nginx to proxy to localhost:8000 and :8501
```

---

## Azure Deployment

### Azure Container Instances (ACI)

1. **Create Container Registry:**
```bash
az acr create --resource-group myResourceGroup \
  --name mycontainerregistry --sku Basic
```

2. **Build and Push:**
```bash
az acr build --registry mycontainerregistry \
  --image spam-classifier:latest .
```

3. **Deploy to ACI:**
```bash
az container create \
  --resource-group myResourceGroup \
  --name spam-classifier \
  --image mycontainerregistry.azurecr.io/spam-classifier:latest \
  --ports 8000 8501 \
  --registry-login-server mycontainerregistry.azurecr.io \
  --registry-username <username> \
  --registry-password <password>
```

### App Service

1. **Create App Service Plan:**
```bash
az appservice plan create \
  --name spamClassifierPlan \
  --resource-group myResourceGroup \
  --sku B1 --is-linux
```

2. **Create Web App:**
```bash
az webapp create \
  --resource-group myResourceGroup \
  --plan spamClassifierPlan \
  --name spam-classifier
```

3. **Configure and Deploy:**
```bash
az webapp deployment source config-zip \
  --resource-group myResourceGroup \
  --name spam-classifier \
  --src deployment.zip
```

---

## Environment Variables

Configure these for production:

```env
# API
API_HOST=0.0.0.0
API_PORT=8000

# Streamlit
STREAMLIT_SERVER_PORT=8501
STREAMLIT_SERVER_ADDRESS=0.0.0.0

# Models
MODEL_PATH=spam_classifier.pkl
VECTORIZER_PATH=vectorizer.pkl

# Environment
ENVIRONMENT=production
DEBUG=False
```

---

## Monitoring & Logging

### CloudWatch (AWS)
```bash
# View logs
aws logs tail /aws/ecs/spam-classifier --follow
```

### Stackdriver (Google Cloud)
```bash
gcloud logging read "resource.type=cloud_run_revision" --limit 50
```

### Application Insights (Azure)
- Configured in Azure Portal
- Dashboard provides real-time metrics

---

## Performance Optimization

### Caching
- Use Redis for model caching
- Cache predictions for common inputs

### Load Balancing
- Use cloud provider's load balancer
- Configure auto-scaling based on CPU/memory

### Database
- Add persistent storage for logs
- Consider PostgreSQL for data persistence

---

## Security Best Practices

1. **Environment Variables**
   - Never commit `.env` files
   - Use cloud provider's secret management

2. **CORS**
   - Configure allowed origins
   - Restrict in production

3. **HTTPS**
   - Enable SSL/TLS certificates
   - Use Let's Encrypt for free certificates

4. **Rate Limiting**
   - Add to FastAPI
   - Prevent abuse

5. **Authentication**
   - Add API key validation
   - Consider OAuth2 for UI

---

## Cost Estimation

| Platform | Estimate | Notes |
|----------|----------|-------|
| Heroku | $7-50/month | Free tier discontinued |
| AWS ECS | $15-100/month | Fargate pricing |
| Google Cloud Run | $0-50/month | Pay per request |
| DigitalOcean | $5-20/month | Simple pricing |
| Azure | $10-50/month | Variable pricing |

---

## Troubleshooting

### Application won't start
- Check logs for errors
- Verify environment variables
- Ensure model files are present

### High latency
- Check resource allocation
- Consider scaling up
- Add caching

### Port conflicts
- Use different ports
- Check port availability
- Configure firewall

---

## Support & Resources

- [Docker Documentation](https://docs.docker.com/)
- [FastAPI Deployment](https://fastapi.tiangolo.com/deployment/)
- [Streamlit Cloud](https://streamlit.io/cloud)
- Platform-specific documentation

---

**Happy Deploying! 🚀**
