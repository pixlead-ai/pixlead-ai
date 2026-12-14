# PixLead AI — Complete Deployment Guide

## Overview
PixLead AI is an AI-powered lead generation and outreach system built for Pixarch.

## Project Structure
```
pixlead-prototype/
├── frontend/                  # HTML dashboards
├── backend/                   # FastAPI application
│   ├── app/
│   │   ├── main.py
│   │   ├── models.py
│   │   └── email_service.py
│   ├── requirements.txt
│   └── Dockerfile
├── infrastructure/terraform/  # AWS infrastructure
├── docker-compose.yml
└── README.md
```

## 1. Local Development

### Backend
```bash
cd backend
pip install -r requirements.txt
uvicorn app.main:app --reload
```
Open: http://localhost:8000/docs

### Frontend
Open any HTML file in `frontend/` folder in browser.

## 2. Docker Deployment

```bash
docker-compose up --build
```

## 3. AWS Deployment (Recommended)

### Prerequisites
- AWS Account
- AWS CLI configured
- Terraform installed

### Steps
```bash
cd infrastructure/terraform
terraform init
terraform plan
terraform apply
```

### Next AWS Components to Add
- ECS Fargate (for backend)
- RDS PostgreSQL
- Application Load Balancer
- Route 53 (for leads.pixarch.net)
- SES (for emails)

## 4. Production Checklist

- [ ] Connect real marketing email accounts
- [ ] Set up AWS SES
- [ ] Deploy RDS PostgreSQL
- [ ] Configure domain (leads.pixarch.net)
- [ ] Set up SSL
- [ ] Add authentication
- [ ] Enable monitoring (CloudWatch)

## 5. Roles

| Role | Responsibility |
|------|----------------|
| IT Admin | Infrastructure, AWS, security |
| Marketing Head | Team management, campaigns |
| Marketing User | Daily lead handling |

## Support
Contact for further development.
