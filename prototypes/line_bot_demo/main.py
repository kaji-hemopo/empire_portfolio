from fastapi import FastAPI, Request
from pydantic import BaseModel
from typing import List, Dict, Any
import re

app = FastAPI(title="LINE Bot Demo - JP Tax Handler")

class Message(BaseModel):
    type: str
    text: str

class Event(BaseModel):
    type: str
    message: Message
    replyToken: str  # Mock, real would use for reply

class WebhookBody(BaseModel):
    events: List[Event]

@app.get("/")
def health():
    return {"status": "LINE Bot Demo running", "description": "JP Invoice Tax Calculator"}

@app.post("/webhook")
async def webhook(body: WebhookBody):
    for event in body.events:
        if event.type == "message" and event.message.type == "text":
            text = event.message.text
            
            # Simple JP invoice tax parser (mock LLM)
            reply = process_invoice(text)
            
            print(f"Input: {text[:50]}...")
            print(f"Reply: {reply}")
            # Real: line_bot_api.reply_message(event.replyToken, [{"type": "text", "text": reply}])
    
    return {"status": "ok"}

def process_invoice(text: str) -> str:
    # Extract last numeric value as subtotal (simple regex)
    prices = re.findall(r'[\d,]+(?:\.\d+)?', text)
    if not prices:
        return "有効な金額が見つかりません。請求書テキストを送信してください。"
    
    try:
        subtotal = float(re.sub(r'[,\s]', '', prices[-1]))
        tax_rate = 0.10  # JP consumption tax
        tax = subtotal * tax_rate
        total = subtotal + tax
        
        return f"消費税計算完了:\\n小計: {subtotal:,.0f}円\\n消費税({tax_rate*100}%): {tax:,.0f}円\\n合計: {total:,.0f}円"
    except ValueError:
        return "金額解析エラー。数値を確認してください。"

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
