from celery import Celery

app = Celery(
    "my_app",
    broker="redis://localhost:6379/0",
    backend="redis://localhost:6379/1",
    include=["tasks"]
)

app.conf.update(
    task_track_started=True,

    task_routes={
        "tasks.send_email": {"queue": "emails"},
        "tasks.process_pdf": {"queue": "documents"},
        "tasks.generate_report": {"queue": "reports"},
    }
)