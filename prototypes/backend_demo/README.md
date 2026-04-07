# Freelance Backend Services Demo
## MVP: FastAPI Invoice API + LINE Webhook Handler

**Purpose:** Demo for Lancers.jp/Upwork gigs: serverless API (invoice validation + LINE bot integration). Targets JP clients (manufacturing/finance needing backend for LINE notifications + tax compliance).

**Tech Stack:**
- FastAPI (async, auto-docs)
- Pydantic (validation)
- pdfplumber (JP tax PDF extraction)
- LINE Bot SDK (webhook handling)

**Endpoints:**
- `POST /validate-invoice`: Upload PDF → validate 消費税 (10% check)
- `POST /line-webhook`: LINE Messaging API webhook (echo + invoice status)

**Run Locally:**
```
pip install -r requirements.txt
uvicorn main:app --reload --port 8000
```

**Production:**
- Deploy: AWS Lambda + API Gateway (via IaC prototype)
- LINE: Ngrok tunnel → LINE channel webhook URL

**Automation Estimate:** 75% LLM-codegen (spec → code), human: domain rules/security.

**Validation:** Local test → PASS (tax check, LINE mock).

**Gig Fit:** ¥1M–¥4M projects (LINE API + backend). Bundle w/ IaC deploy.
