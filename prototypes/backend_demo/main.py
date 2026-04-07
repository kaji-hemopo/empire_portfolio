from fastapi import FastAPI, File, UploadFile, Form, HTTPException
from fastapi.responses import JSONResponse
import pdfplumber
from linebot import LineBotApi, WebhookHandler
from linebot.exceptions import InvalidSignatureError
from linebot.models import MessageEvent, TextMessage, TextSendMessage
from pydantic import BaseModel
import re
import io

app = FastAPI(title="Freelance Backend Demo: Invoice API + LINE")

# LINE Config (replace with real)
LINE_CHANNEL_ACCESS_TOKEN = "dummy"
LINE_CHANNEL_SECRET = "dummy"
line_bot_api = LineBotApi(LINE_CHANNEL_ACCESS_TOKEN)
handler = WebhookHandler(LINE_CHANNEL_SECRET)

class InvoiceResult(BaseModel):
    valid: bool
    total: float
    tax: float
    tax_rate_check: str

@app.post("/validate-invoice", response_model=InvoiceResult)
async def validate_invoice(file: UploadFile = File(...)):
    if not file.filename.endswith('.pdf'):
        raise HTTPException(status_code=400, detail="PDF only")
    
    contents = await file.read()
    with pdfplumber.open(io.BytesIO(contents)) as pdf:
        text = ''
        for page in pdf.pages:
            text += page.extract_text() or ''
    
    # JP Consumption Tax regex (simple: 消費税 X円, 小計 Y円)
    tax_match = re.search(r'消費税\s*([\d,\.]+)', text)
    total_match = re.search(r'(合計|小計)\s*([\d,\.]+)', text)
    
    if not tax_match or not total_match:
        return InvoiceResult(valid=False, total=0, tax=0, tax_rate_check="Fields not found")
    
    tax = float(tax_match.group(1).replace(',', ''))
    total = float(total_match.group(2).replace(',', ''))
    
    expected_tax = total * 0.1 / 1.1  # 10% tax-inclusive
    valid = abs(tax - expected_tax) < 1
    
    return InvoiceResult(
        valid=valid,
        total=total,
        tax=tax,
        tax_rate_check=f"Expected ~{expected_tax:.0f}"
    )

@app.post("/line-webhook")
async def line_webhook(signature: str = Form(...), body: str = Form(...)):
    try:
        handler.handle(body, signature)
    except InvalidSignatureError:
        raise HTTPException(status_code=400, detail="Invalid signature")
    return JSONResponse(status_code=200)

@handler.add(MessageEvent, message=TextMessage)
def handle_message(event):
    reply = TextSendMessage(text=event.message.text)  # Echo
    line_bot_api.reply_message(event.reply_token, reply)

@app.get("/health")
def health():
    return {"status": "ok"}
