
import asyncio


async def generate_report():
    try:
        print("Report generation started...")

        await asyncio.sleep(10)

        print("Report generated successfully!")

    except asyncio.CancelledError:
        print("Report generation was cancelled!")
        raise


async def main():
    task = asyncio.create_task(generate_report())

    # Simulate other application work
    await asyncio.sleep(2)

    print("User requested cancellation.")

    task.cancel()

    try:
        await task
    except asyncio.CancelledError:
        print("Task cancellation handled by main!")


asyncio.run(main())
