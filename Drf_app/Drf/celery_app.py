
from celery import Celery
import time

celery = Celery("tasks",broker="redis://localhost:6379/0",backend="redis://localhost:6379/0")

@celery.task
def log_information(msg: str):
    print(f"Processing message , Task start : {msg}")

    time.sleep(10)

    print("Task finish")

    return {"message": "Information sent successfully","original_message": msg}
