
from tasks import call_external_api
import time

result = call_external_api.delay()

print("Task submitted!")
print("Task ID:", result.id)

while not result.ready():
    print("Current state:", result.state)
    time.sleep(1)

print("Final state:", result.state)

if result.successful():
    print("Result:", result.get())
else:
    print("Task failed:", result.result)
