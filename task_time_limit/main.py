from tasks import process_data

result = process_data.delay()

print("Task submitted!")
print("Task ID:", result.id)