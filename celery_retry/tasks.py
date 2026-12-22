
from celery_app import app
import time


@app.task(
    bind=True,
    max_retries=3,
    default_retry_delay=2
)
def call_external_api(self):
    try:
        print(f"Attempt: {self.request.retries + 1}")

        # Simulate API failure
        if self.request.retries < 2:
            raise ConnectionError("External API is unavailable")

        print("API call successful!")

        return {
            "status": "success",
            "message": "API call completed"
        }

    except ConnectionError as exc:
        print(f"API failed: {exc}")

        raise self.retry(exc=exc)
