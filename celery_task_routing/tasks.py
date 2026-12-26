from celery_app import app
import time

@app.task
def send_email():
    print("Sending email...")
    time.sleep(3)
    return "Email sent"

@app.task
def process_pdf():
    print("Processing PDF...")
    time.sleep(5)
    return "PDF processed"

@app.task
def generate_report():
    print("Generating AI report...")
    time.sleep(8)
    return "Report generated"