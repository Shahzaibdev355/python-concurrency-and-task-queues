
from celery_app import app
import time


@app.task
def send_email(email: str):
    print(f"Sending email to {email}...")
    time.sleep(5)
    print("Email sent!")
    return "Email sent successfully"


@app.task
def send_notification(user_id: int):
    print(f"Sending notification to user {user_id}...")
    time.sleep(3)
    print("Notification sent!")
    return "Notification sent successfully"


@app.task
def generate_invoice(order_id: int):
    print(f"Generating invoice for order {order_id}...")
    time.sleep(4)
    print("Invoice generated!")
    return "Invoice generated successfully"
