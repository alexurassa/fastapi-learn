from fastapi import BackgroundTasks, APIRouter

router = APIRouter(prefix="/notifications", tags=["Notifications"])


# task function
def write_notification(email: str, message: str = ""):
    with open("log.txt", mode="+w") as log_file:
        log_file.write(f"Notification for {email}: {message}")
        log_file.close()


# router
@router.post("/{email}")
async def send_notification(email: str, bg_tasks: BackgroundTasks):
    bg_tasks.add_task(write_notification, email, message="some notification for you")
    return {"message": "Notification sent to your account"}
