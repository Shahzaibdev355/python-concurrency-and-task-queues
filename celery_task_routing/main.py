from tasks import send_email, process_pdf, generate_report

send_email.delay()
process_pdf.delay()
generate_report.delay()

print("All tasks submitted!")


# celery -A celery_app worker -Q emails --loglevel=info --pool=threads --concurrency=2
# celery -A celery_app worker -Q documents --loglevel=info --pool=threads --concurrency=2
# celery -A celery_app worker -Q reports --loglevel=info --pool=threads --concurrency=2