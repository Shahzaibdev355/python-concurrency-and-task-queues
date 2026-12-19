
import asyncio


async def send_email():
    print("Sending email...")
    await asyncio.sleep(3)
    print("Email sent successfully!")


async def send_notification():
    print("Sending notification...")
    await asyncio.sleep(2)
    print("Notification sent successfully!")


async def generate_invoice():
    print("Generating invoice...")
    await asyncio.sleep(4)
    print("Invoice generated successfully!")


async def place_order():
    print("Order placed successfully!")

    # Schedule all background tasks
    email_task = asyncio.create_task(send_email())
    notification_task = asyncio.create_task(send_notification())
    invoice_task = asyncio.create_task(generate_invoice())

    print("Order response sent to user!")

    # Wait for all background tasks to finish
    await asyncio.gather(
        email_task,
        notification_task,
        invoice_task
    )


asyncio.run(place_order())
