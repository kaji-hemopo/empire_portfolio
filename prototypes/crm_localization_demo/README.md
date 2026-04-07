# CRM Localization Demo
## Overview
Fast Python CLI for localizing CRM data (HubSpot/Pipedrive/Salesforce-style JSON) to JP:
- ¥ currency conversion (mock USD→JPY @140)
- JP date format (YYYY年MM月DD日)
- Field label translations (EN→JP)
- 85% automatable; extend w/ LLM for full UI/localization.

**Pricing:** $10k basic (JSON/CLI), $20k full (API/UI bundle w/ backend_demo).

## Run
```bash
pip install -r requirements.txt  # none needed
python demo.py
```
Input: `sample_crm.json` → Output: `localized_crm.json`

## Sample
**Input:** USD amounts, ISO dates, EN labels.
**Output:** ¥, JP dates, JP labels.

## Prod
- FastAPI wrapper (like line_bot_demo).
- Integrate LLM (e.g., grok) for dynamic translations.
- Deploy: ngrok/EC2 (see ec2_deploy.sh).

**Automation Fit:** 85% (rules + LLM).