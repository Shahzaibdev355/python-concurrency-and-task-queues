
from tasks import send_email, send_notification, generate_invoice
import time

# Submit three independent tasks
email_task = send_email.delay("test@example.com")
notification_task = send_notification.delay(101)
invoice_task = generate_invoice.delay(5001)

print("All tasks submitted!")

# Wait for all tasks to finish
results = [email_task, notification_task, invoice_task]

while not all(task.ready() for task in results):
    for task in results:
        print(f"{task.id}: {task.state}")
    print("-------------------")
    time.sleep(1)

# Display results
for task in results:
    if task.successful():
        print("Result:", task.get())
    else:
        print("Task failed:", task.id)
