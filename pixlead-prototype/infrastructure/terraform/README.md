# PixLead AI - AWS Infrastructure

## Prerequisites
- AWS CLI configured
- Terraform installed

## Deploy

```bash
cd infrastructure/terraform
terraform init
terraform plan
terraform apply
```

## What this creates
- VPC
- 2 Public Subnets
- Internet Gateway
- Route Tables
- Security Group for backend

## Next Steps
- Add ECS / EC2 for backend
- Add RDS for PostgreSQL
- Add ALB
- Add Route 53 for custom domain
