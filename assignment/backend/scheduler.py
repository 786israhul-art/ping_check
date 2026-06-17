from apscheduler.schedulers.background import BackgroundScheduler
from ping_service import check_all_urls

scheduler = BackgroundScheduler()

def start_scheduler():
    scheduler.add_job(
        check_all_urls,
        'interval',
        minutes=1
    )

    scheduler.start()