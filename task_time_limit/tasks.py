from celery_app import app
from celery.exceptions import SoftTimeLimitExceeded
import time

@app.task(soft_time_limit=5, time_limit=10)
def process_data():
    try:
        print("Processing started...")
        time.sleep(15)
        return "Processing completed"

    except SoftTimeLimitExceeded:
        print("Soft time limit exceeded!")
        return "Task stopped gracefully"