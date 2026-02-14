# Deployment Guide - CHAT-Bot with N8n webhook

This guide covers deploying CHAT-Bot with N8n webhook to various platforms.

## Table of Contents

1. [Local Development](#local-development)
2. [Docker Deployment](#docker-deployment)
3. [Heroku Deployment](#heroku-deployment)
4. [AWS Deployment](#aws-deployment)
5. [DigitalOcean Deployment](#digitalocean-deployment)
6. [Production Checklist](#production-checklist)

## Local Development

### Quick Start

```bash
# Clone repository
git clone https://github.com/yourusername/embsys-intelligence.git
cd embsys-intelligence

# Create virtual environment
python3 -m venv .venv
source .venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Configure environment
cp .env.example .env
# Edit .env with your GEMINI_API_KEY

# Run application
python app.py
```

Visit: http://localhost:4000

## Docker Deployment

### Prerequisites

- Docker installed
- Docker Hub account (for pushing images)

### Build Docker Image

Create `Dockerfile`:

```dockerfile
FROM python:3.11-slim

WORKDIR /app

# Install system dependencies
RUN apt-get update && apt-get install -y \
    gcc \
    && rm -rf /var/lib/apt/lists/*

# Copy requirements and install Python dependencies
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy application code
COPY . .

# Create uploads directory
RUN mkdir -p uploads

# Set environment variables
ENV FLASK_APP=app.py
ENV PYTHONUNBUFFERED=1

# Expose port
EXPOSE 4000

# Health check
HEALTHCHECK --interval=30s --timeout=10s --start-period=5s --retries=3 \
    CMD python -c "import requests; requests.get('http://localhost:4000/health')"

# Run application
CMD ["python", "app.py"]
```

Create `.dockerignore`:

```
.git
.gitignore
.venv
venv
__pycache__
*.pyc
.pytest_cache
.vscode
.idea
.DS_Store
uploads/*
chroma_db/*
*.log
.env
```

### Build and Run

```bash
# Build image
docker build -t embsys-intelligence:latest .

# Run container
docker run -p 4000:4000 \
  --env-file .env \
  -v $(pwd)/uploads:/app/uploads \
  -v $(pwd)/chroma_db:/app/chroma_db \
  embsys-intelligence:latest

# Run in background
docker run -d -p 4000:4000 \
  --env-file .env \
  -v $(pwd)/uploads:/app/uploads \
  -v $(pwd)/chroma_db:/app/chroma_db \
  --name embsys \
  embsys-intelligence:latest

# View logs
docker logs embsys

# Stop container
docker stop embsys
```

### Docker Compose

Create `docker-compose.yml`:

```yaml
version: '3.8'

services:
  embsys:
    build: .
    ports:
      - "4000:4000"
    environment:
      - GEMINI_API_KEY=${GEMINI_API_KEY}
      - API_PORT=4000
      - DEBUG=false
    volumes:
      - ./uploads:/app/uploads
      - ./chroma_db:/app/chroma_db
    restart: unless-stopped
    healthcheck:
      test: ["CMD", "curl", "-f", "http://localhost:4000/health"]
      interval: 30s
      timeout: 10s
      retries: 3
      start_period: 5s
```

Run with Docker Compose:

```bash
# Start
docker-compose up -d

# View logs
docker-compose logs -f

# Stop
docker-compose down
```

## Heroku Deployment

### Prerequisites

- Heroku account
- Heroku CLI installed

### Setup

```bash
# Login to Heroku
heroku login

# Create app
heroku create your-app-name

# Set environment variables
heroku config:set GEMINI_API_KEY=your_key_here
heroku config:set DEBUG=false
heroku config:set API_PORT=5000

# View config
heroku config
```

### Create Procfile

```
web: gunicorn -w 4 -b 0.0.0.0:$PORT app:app
```

### Update requirements.txt

Add gunicorn:

```bash
pip install gunicorn
pip freeze > requirements.txt
```

### Deploy

```bash
# Deploy to Heroku
git push heroku main

# View logs
heroku logs --tail

# Scale dynos
heroku ps:scale web=1

# Open app
heroku open
```

### Troubleshooting

```bash
# Check dyno status
heroku ps

# Restart dyno
heroku restart

# View recent logs
heroku logs --num=50
```

## AWS Deployment

### Option 1: Elastic Beanstalk

```bash
# Install EB CLI
pip install awsebcli

# Initialize
eb init -p python-3.11 chat-bot-n8n-webhook

# Create environment
eb create chatbot-prod

# Set environment variables
eb setenv GEMINI_API_KEY=your_key_here DEBUG=false

# Deploy
eb deploy

# View logs
eb logs

# Open app
eb open
```

### Option 2: EC2

```bash
# SSH into instance
ssh -i your-key.pem ec2-user@your-instance-ip

# Install dependencies
sudo yum update -y
sudo yum install python3 python3-pip -y

# Clone repository
git clone https://github.com/yourusername/chat-bot-n8n-webhook.git
cd chat-bot-n8n-webhook

# Setup
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt

# Configure
cp .env.example .env
# Edit .env with your settings

# Install Gunicorn
pip install gunicorn

# Run with systemd
sudo nano /etc/systemd/system/embsys.service
```

Create systemd service file:

```ini
[Unit]
Description=CHAT-Bot with N8n webhook
After=network.target

[Service]
User=ec2-user
WorkingDirectory=/home/ec2-user/chat-bot-n8n-webhook
Environment="PATH=/home/ec2-user/chat-bot-n8n-webhook/venv/bin"
ExecStart=/home/ec2-user/chat-bot-n8n-webhook/venv/bin/gunicorn -w 4 -b 0.0.0.0:4000 app:app

[Install]
WantedBy=multi-user.target
```

```bash
# Enable and start service
sudo systemctl enable embsys
sudo systemctl start embsys
sudo systemctl status embsys
```

## DigitalOcean Deployment

### Create Droplet

1. Create Ubuntu 22.04 droplet
2. SSH into droplet
3. Follow EC2 instructions above

### Using App Platform

1. Connect GitHub repository
2. Set environment variables
3. Deploy

## Production Checklist

### Security

- [ ] Set `DEBUG=false` in production
- [ ] Use strong `SECRET_KEY`
- [ ] Enable HTTPS/SSL
- [ ] Set secure CORS origins
- [ ] Validate all file uploads
- [ ] Use environment variables for secrets
- [ ] Enable rate limiting
- [ ] Set up firewall rules

### Performance

- [ ] Use production WSGI server (Gunicorn)
- [ ] Enable caching headers
- [ ] Optimize database queries
- [ ] Use CDN for static files
- [ ] Monitor memory usage
- [ ] Set up log rotation

### Monitoring

- [ ] Set up error tracking (Sentry)
- [ ] Enable application monitoring
- [ ] Set up uptime monitoring
- [ ] Configure alerts
- [ ] Monitor API response times
- [ ] Track resource usage

### Backup & Recovery

- [ ] Backup vector database regularly
- [ ] Backup uploaded documents
- [ ] Test restore procedures
- [ ] Document recovery steps
- [ ] Set up automated backups

### Maintenance

- [ ] Keep dependencies updated
- [ ] Monitor security advisories
- [ ] Review logs regularly
- [ ] Update documentation
- [ ] Plan capacity upgrades

## Environment Variables for Production

```env
# Security
DEBUG=false
SECRET_KEY=your-very-secure-random-key

# API
GEMINI_API_KEY=your_production_key
API_HOST=0.0.0.0
API_PORT=5000

# Performance
CHUNK_SIZE=1000
DEFAULT_SEARCH_K=5

# Limits
MAX_FILE_SIZE_MB=32

# Logging
LOG_LEVEL=WARNING

# CORS
CORS_ORIGINS=https://yourdomain.com,https://www.yourdomain.com
```

## Scaling Considerations

### Horizontal Scaling

- Use load balancer (Nginx, HAProxy)
- Run multiple app instances
- Use shared vector database
- Implement session management

### Vertical Scaling

- Increase server resources
- Optimize code performance
- Cache frequently accessed data
- Use async processing

## Monitoring & Logging

### Application Monitoring

```python
# Add to app.py
import logging
from logging.handlers import RotatingFileHandler

handler = RotatingFileHandler('app.log', maxBytes=10485760, backupCount=10)
handler.setLevel(logging.INFO)
app.logger.addHandler(handler)
```

### Log Aggregation

- Use ELK Stack (Elasticsearch, Logstash, Kibana)
- Use CloudWatch (AWS)
- Use Stackdriver (Google Cloud)

## Troubleshooting

### Port Already in Use

```bash
# Find process using port
lsof -i :4000

# Kill process
kill -9 <PID>
```

### Memory Issues

```bash
# Monitor memory
free -h

# Restart application
systemctl restart embsys
```

### Database Connection Issues

```bash
# Clear vector database
rm -rf chroma_db/

# Restart application
systemctl restart embsys
```

## Support

For deployment issues:
- Check logs: `docker logs` or `heroku logs`
- Review error messages
- Check environment variables
- Verify file permissions
- Test connectivity

---

**Last Updated**: February 2026
