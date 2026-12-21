

# creates and configures the celery application

from celery import Celery

app = Celery(
    "my_app",

    # using in-memory broker and backend for simplicity
    # broker = "memory://",
    # backend = "cache+memory://"

    # now conencted to redis broker
    broker="redis://localhost:6379/0",
    backend="redis://localhost:6379/1",
    include=["tasks"]
)


# task_track_started=True enables tracking of the STARTED state.
app.conf.update(
    task_track_started = True
)


# celery -A celery_app worker --loglevel=info --pool=solo