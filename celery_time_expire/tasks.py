from celery_app import app
import time

@app.task
def send_email(email):
    print(f"Sending email to {email}...")
    time.sleep(5)
    print("Email sent!")
    return "Email sent successfully"