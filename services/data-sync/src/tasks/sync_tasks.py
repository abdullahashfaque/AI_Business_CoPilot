from src.celery_app import celery_app

@celery_app.task
def sync_data_task():
    print("Syncing data...")
    return {"status": "success"}
