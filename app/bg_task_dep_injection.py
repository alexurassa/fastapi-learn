from fastapi import BackgroundTasks, Query, FastAPI, Depends
from typing import Annotated

app = FastAPI()


def write_log(message: str):
    with open("log.txt", mode="a") as file:
        file.write(message)
        file.close()


async def get_query(q: Annotated[str, Query()], bg_tasks: BackgroundTasks):
    if q:
        message = f"found query: {q}\n"
        bg_tasks.add_task(write_log, message)
    return q


@app.get("/notifications/")
async def send_notification(
    email: str, q: Annotated[str, Depends(get_query)], bg_tasks: BackgroundTasks
):
    message = f"Message for {email}"
    bg_tasks.add_task(write_log, message)
    return {"message": "Message Sent"}
