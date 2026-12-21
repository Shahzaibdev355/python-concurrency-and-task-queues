

# creates and configures the celery application

from celery import Celery

app = Celery(
    "my_app",

    # using in-memory broker and backend for simplicity
    broker = "memory://",
    backend = "cache+memory://"

)