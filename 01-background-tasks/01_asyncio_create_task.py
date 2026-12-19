import asyncio


async def send_email():

    print("Sending email...")

    await asyncio.sleep(5)  # api call to send email

    print("Email sent Successfully")


async def place_order():
    print("Placing order...")

    # schedule a background task to send email

    task = asyncio.create_task(send_email())

    print("Order placed Successfully")
    print("response sent to client")

    await task


async def main():
    await place_order()


asyncio.run(main())