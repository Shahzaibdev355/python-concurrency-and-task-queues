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

# --pool=solo
# This means one task executes at a time.


# Celery concurrency by changing how many tasks your worker can execute at the same time.

# Since you're on Windows, we'll use the threads pool for this local demonstration. Celery's prefork process pool is primarily intended 
# for Unix-like production environments.

# Start the worker:
# celery -A celery_app worker --loglevel=info --pool=threads --concurrency=3



# --pool=threads: Uses multiple threads.
# --concurrency=3: Allows up to 3 tasks to execute simultaneously.


# solo	One task at a time
# threads	Multiple threads
# concurrency=3	Maximum 3 concurrent executions
# prefork	Multiple worker processes

# One important distinction: threads are useful for I/O-bound tasks, such as API calls, emails and database operations. 
# CPU-heavy Python tasks generally benefit more from process-based execution.