from tasks import send_email

result = send_email.apply_async(
    args=["test@example.com"],
    expires=10
)

print("Task submitted!")
print("Task ID:", result.id)

# Celery submits the task to Redis.
# If the task hasn't started within 10 seconds, it expires.
# The worker will not execute an expired task.