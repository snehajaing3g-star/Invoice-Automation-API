from fastapi import FastAPI
from pydantic import BaseModel, Field

app = FastAPI(title="Invoice Automation API", version="1.0.0")

class Item(BaseModel):
    name: str
    quantity: int = Field(gt=0)
    unit_price: float = Field(ge=0)

class Invoice(BaseModel):
    customer: str
    items: list[Item]
    tax_rate: float = Field(default=0, ge=0, le=100)

@app.get("/health")
def health():
    return {"status": "ok"}

@app.post("/invoices/calculate")
def calculate(invoice: Invoice):
    subtotal = sum(i.quantity * i.unit_price for i in invoice.items)
    tax = round(subtotal * invoice.tax_rate / 100, 2)
    total = round(subtotal + tax, 2)

    return {
        "customer": invoice.customer,
        "subtotal": round(subtotal, 2),
        "tax": tax,
        "total": total,
        "status": "ready_for_automation",
    }
