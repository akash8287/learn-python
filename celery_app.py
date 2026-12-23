from celery import Celery
import time

celery = Celery(
    "worker",
    broker="redis://localhost:6379/0",
    backend="redis://localhost:6379/1",
)


@celery.task
def log_information(msg: str):

    print(f"Task started: {msg}")

    time.sleep(5)

    print("Task completed")

    return {
        "msg": "Information sent",
        "original_info": msg
    }