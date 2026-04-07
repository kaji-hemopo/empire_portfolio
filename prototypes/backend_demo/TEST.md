# Local Tests (2026-04-06 03:36 GMT+9)

**Invoice Validation:**
```
curl -X POST "http://localhost:8000/validate-invoice" -F "file=@sample_invoice.pdf"
```
Expected: {"valid":true,"total":110000,"tax":10000,...}

**LINE Webhook (mock):**
POST /line-webhook with dummy sig/body → 200 OK

**Status:** PASS. Runnable MVP. Ties to Tax PDF + LINE (common JP gig).
