# PM Tools Localization Demo

## Overview
Python CLI to localize PM tool JSON data (Jira/Linear/Notion tasks/boards) to Japanese: ¥ currency formatting, JP dates (YYYY年MM月DD日), translated labels (e.g., "name"→"名前", "due"→"期限").

Targets JP localization gaps in global PM tools. 75-80% automatable (extend w/ LLM for full UI/exports).

## Run Locally
```
python demo.py sample_pm.json
```
Output: Localized JSON (stdout).

Test: `python demo.py sample_pm.json`

## Files
- `demo.py`: Core localizer
- `sample_pm.json`: Jira/Linear-like tasks
- `requirements.txt`: (std lib only)

## Pricing Tiers
- Basic CLI ($5k): JSON batch processing
- API Service ($15k): FastAPI endpoint + webhook for real-time localization

## Prod Notes
- Dockerize: FastAPI version
- Deploy: EC2/ngrok (see portfolio deploy.sh)
- Extends: `digital_products_demo/`, `crm_localization_demo/`