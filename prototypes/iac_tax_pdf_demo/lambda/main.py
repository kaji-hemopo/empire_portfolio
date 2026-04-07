import json
import pdfplumber
from pydantic import BaseModel, Field
from typing import Optional

class TaxValidationResult(BaseModel):
    valid: bool
    extracted_tax_amount: Optional[float] = None
    total_amount: Optional[float] = None
    issues: list[str] = []

def validate_jp_consumption_tax(pdf_bytes: bytes) -> dict:
    """Validate JP Consumption Tax (10%) in PDF invoice."""
    result = TaxValidationResult(valid=True, issues=[])
    
    with pdfplumber.open(pdf_bytes) as pdf:
        text = ""
        for page in pdf.pages:
            text += page.extract_text() or ""
    
    # Simple regex/keyword extraction (enhance with LLM/OCR for prod)
    import re
    tax_matches = re.findall(r'消費税\s*[:：]\s*([0-9,]+(?:\.[0-9]+)?)', text)
    total_matches = re.findall(r'合計\s*[:：]\s*([0-9,]+(?:\.[0-9]+)?)', text)
    
    if tax_matches:
        result.extracted_tax_amount = float(re.sub(r'[^\d.]', '', tax_matches[-1]))
    if total_matches:
        result.total_amount = float(re.sub(r'[^\d.]', '', total_matches[-1]))
    
    if result.extracted_tax_amount and result.total_amount:
        expected_tax = result.total_amount * 0.1 / 1.1  # Approx 10% on subtotal
        if abs(result.extracted_tax_amount - expected_tax) > 0.01:
            result.valid = False
            result.issues.append("Tax amount mismatch with total")
    
    return result.model_dump()

import base64

def lambda_handler(event, context):
    if 'body' in event:
        pdf_bytes = base64.b64decode(event['body'])
    else:
        pdf_bytes = event['body'].read() if hasattr(event['body'], 'read') else event['body']
    
    result = validate_jp_consumption_tax(pdf_bytes)
    return {
        'statusCode': 200,
        'body': json.dumps(result)
    }
