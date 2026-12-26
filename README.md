# Python Concurrency & Task Queues

A hands-on learning repository covering Python background tasks, FastAPI
background tasks, and Celery for building background job processing
systems.

The goal is to understand how background work is executed, queued,
retried, scheduled, and distributed across workers through practical
examples.

## Topics Covered

### Background Tasks

-   Python background-task fundamentals
-   FastAPI `BackgroundTasks`
-   Understanding work that runs outside the request-response cycle

### Celery

-   Celery application and task setup
-   Message broker, result backend, and workers
-   Submitting tasks with `.delay()` and `.apply_async()`
-   Task states and execution
-   Multiple tasks and worker concurrency
-   Automatic retries and transient failures
-   Task expiration
-   Soft and hard task time limits
-   Task routing and multiple queues
-   Periodic task scheduling with Celery Beat

## Repository Structure

``` text
.
├── 01-background-tasks/
├── 02-fastapi-background-tasks/
├── celery-basics/
├── celery_beat/
├── celery_multiple_tasks/
├── celery_retry/
├── celery_task_routing/
├── celery_time_expire/
├── task_time_limit/
├── requirements.txt
└── pyproject.toml
```

Each topic is kept in its own directory so the examples can be explored
independently.

## Tech Stack

-   Python
-   FastAPI
-   Celery
-   Redis
-   Docker (for running Redis locally)

## Prerequisites

-   Python installed
-   Redis running locally (for example, through Docker)
-   Basic familiarity with Python

## Getting Started

### 1. Clone the repository

``` bash
git clone <YOUR_REPOSITORY_URL>
cd python-concurrency-and-task-queues
```

### 2. Create and activate a virtual environment

**Windows PowerShell**

``` powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

**Linux / macOS**

``` bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install dependencies

``` bash
pip install -r requirements.txt
```

### 4. Start Redis

If you use Docker, start a local Redis container:

``` bash
docker run -d --name redis-cache -p 6379:6379 redis:latest
```

If the container already exists, start it with:

``` bash
docker start redis-cache
```

Make sure the Celery configuration in the example points to your Redis
address. A typical local configuration is:

``` python
broker = "redis://localhost:6379/0"
backend = "redis://localhost:6379/1"
```

## Running a Celery Example

Open separate terminals. Run commands from the relevant example
directory, where its Celery application module is located.

**Terminal 1 --- Start the worker**

``` bash
celery -A celery_app worker --loglevel=info
```

**Terminal 2 --- Submit a task**

``` bash
python main.py
```

The exact command or worker options may vary by example. Check the
relevant code before running it.

### Running Celery Beat

For the Beat example, run the worker and scheduler in separate
terminals:

``` bash
celery -A celery_app worker --loglevel=info
```

``` bash
celery -A celery_app beat --loglevel=info
```

Celery Beat schedules tasks; the worker executes them.

## Key Concepts

  -----------------------------------------------------------------------
  Concept                             Purpose
  ----------------------------------- -----------------------------------
  Message broker                      Holds messages representing queued
                                      tasks

  Celery worker                       Consumes queued tasks and executes
                                      them

  Result backend                      Stores task states and results

  Retry                               Reschedules a task after a
                                      retryable failure

  Task expiration                     Prevents a queued task from
                                      executing after its expiry

  Time limits                         Restrict how long a task may
                                      execute

  Task routing                        Sends task types to designated
                                      queues

  Multiple queues                     Separate workloads so workers can
                                      process them independently

  Celery Beat                         Schedules tasks at defined
                                      intervals or times
  -----------------------------------------------------------------------

## Development Notes

-   These examples are intended for learning and experimentation.
-   A threads-based worker can be useful for basic local exercises on
    Windows.
-   Linux is generally preferred for production Celery deployments,
    especially when using the prefork worker pool.
-   Design tasks with retries, idempotency, and failure handling in
    mind. Depending on broker and worker failure scenarios, a task may
    be delivered more than once.

## Suggested Learning Order

1.  Python background tasks
2.  FastAPI background tasks
3.  Celery basics
4.  Multiple tasks and concurrency
5.  Retries
6.  Task expiration
7.  Task time limits
8.  Task routing and multiple queues
9.  Celery Beat

------------------------------------------------------------------------

A practical learning project for understanding asynchronous work and
background job processing in Python applications.
