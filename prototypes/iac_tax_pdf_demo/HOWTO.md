# HOWTO: Deploy IaC + Tax PDF Demo

1. `cd outputs/iac_tax_pdf_demo/root`
2. `terraform init`
3. `terraform plan` (review)
4. `terraform apply` (deploys VPC + Lambda)

Test Lambda:
- Zip lambda/ dir
- Update root/main.tf with zip path
- Invoke via AWS CLI or API Gateway.

For CI/CD: Push to GitHub, PR triggers plan.
