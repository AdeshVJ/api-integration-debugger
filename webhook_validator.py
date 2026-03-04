import json

def validate_webhook():

    webhook_payload = '''
    {
        "event": "invoice.payment_succeeded",
        "customer_id": "cus_123",
        "amount": 5000,
        "currency": "USD"
    }
    '''

    data = json.loads(webhook_payload)

    print("Webhook Event:", data["event"])
    print("Customer ID:", data["customer_id"])
    print("Amount:", data["amount"])

if __name__ == "__main__":
    validate_webhook()