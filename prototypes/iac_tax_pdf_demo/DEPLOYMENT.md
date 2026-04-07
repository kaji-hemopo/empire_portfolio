# IaC + Tax PDF + Backend Bundle Demo - DEPLOYMENT GUIDE

## Status
- **Terraform:** Installed (v1.5.7). Update recommended: `brew upgrade terraform`.
- **AWS CLI:** Installed (v2.34.24). **BLOCKED: No credentials configured.**
  - Required: `aws configure` or IAM role/env vars.
- **Lambda ZIP:** Created (`lambda_function.zip`, 1304 bytes).
- **API Gateway:** Stub complete → Full integration added.

## Deploy Steps (Post-Creds)
1. `cd outputs/iac_tax_pdf_demo/root`
2. `terraform init` (done)
3. `terraform plan` → Review
4. `terraform apply`
5. Test: POST to API Gateway URL w/ base64 PDF body.

## Backend Integration
- Full API Gateway proxy to Tax PDF Lambda.
- Endpoint: `POST /{proxy+}` → `lambda_handler`.
- Handles JP Consumption Tax validation (10% check).

## Cost Estimate
- VPC/Lambda/API: ~$5-10/mo (free tier eligible).
- Savings: IaC deploy 30min vs manual 4-6hrs.

**Next:** AWS creds → deploy → endpoint URL for demos.