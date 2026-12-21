

# calls and schedules tasks

from tasks import send_email

import time

# .delay() sends the task to the configured broker.
result = send_email.delay("test@example.com")

print("Task Submitted!")

# result.id gives you a unique task identifier.
print(f"Task ID: {result.id}")


while not result.ready():

    # result.state = current task state
    print("current state:", result.state)
    time.sleep(1)


print("final state", result.state)

if result.successful():
    print("Task Result: ", result.get())

else:
    print("Task Failed!")



