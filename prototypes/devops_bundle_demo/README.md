# DevOps Bundles Demo
## Overview
Terraform IaC for AWS EC2 + Prometheus/Grafana monitoring mock + FastAPI backend integration. Bundle for cloud optimization/monitoring services ($15-40k).

**Automation:** 75% (IaC auto-deploy, LLM alerts, API dashboards).

## Run Locally
1. Terraform: `cd terraform/ && terraform init && terraform plan` (mock AWS EC2 + Prometheus exporter).
2. Backend: `pip install -r requirements.txt && uvicorn main:app --reload`
3. Test: `curl http://localhost:8000/metrics` (Prometheus format), `/health`.

## Pricing
- Basic IaC ($15k): Terraform setup + cost opt.
- Full Bundle ($40k): IaC + monitoring + API dashboards + alerts.

## Prod
- AWS free tier EC2 t3.micro.
- Ngrok: `ngrok http 8000`.
- Real Prometheus/Grafana Docker compose.
