# Invoice Automation API

A FastAPI project for validating invoice data, calculating totals, and producing an automation-ready payload.

## Flow

```text
Invoice JSON
    ↓
Validation
    ↓
Subtotal + Tax
    ↓
Payment status
    ↓
CRM / ERP / n8n
```

## Run

```bash
pip install -r requirements.txt
uvicorn app.main:app --reload
```

Open `/docs` for interactive Swagger documentation.

## Example

```json
{
  "customer": "Acme Corp",
  "items": [
    {"name": "Automation setup", "quantity": 2, "unit_price": 500}
  ],
  "tax_rate": 18
}
```

## Skills demonstrated

Python, FastAPI, Pydantic, REST APIs, validation, business logic, automation-ready data design.
