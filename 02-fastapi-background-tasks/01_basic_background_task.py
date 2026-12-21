from fastapi import FastAPI, BackgroundTasks

import time


app = FastAPI()


def send_welocme_email(email: str):

    print(f"Sending welcome email to {email}")

    time.sleep(5)

    print(f"Welcome email sent to {email}")



@app.post("/send-email")
def register_user( email: str,background_tasks: BackgroundTasks):
    print(f"Registering user {email}")

    background_tasks.add_task(send_welocme_email, email)

    return {
        "message": "User registered successfully!",
        "email": email
    }



if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)



# uvicorn 02-fastapi-background-tasks.01_basic_background_task:app --reload