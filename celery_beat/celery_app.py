from celery import Celery

app = Celery(
    "my_app",
    broker="redis://localhost:6379/0",
    backend="redis://localhost:6379/1",
    include=["tasks"]
)

app.conf.update(
    task_track_started=True,

    beat_schedule={
        "cleanup-every-30-seconds": {
            "task": "tasks.cleanup",
            "schedule": 30.0,
        },
    }
)