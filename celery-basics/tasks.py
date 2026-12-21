
# define bg functions

from celery_app import app
import time


@app.task
def send_email(email: str):

    print(f"Sending email to {email}")

    time.sleep(5)

    print(f"Email sent to {email}")

    return {
        "status": "success",
        "email": email
    }