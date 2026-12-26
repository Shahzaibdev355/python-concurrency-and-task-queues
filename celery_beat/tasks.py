from celery_app import app
from datetime import datetime

@app.task
def cleanup():
    print(f"Cleanup running at: {datetime.now()}")
    return "Cleanup completed"