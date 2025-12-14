from apscheduler.schedulers.background import BackgroundScheduler
from pytz import utc
import scheduler_jobs


scheduler = BackgroundScheduler()
scheduler.configure(timezone=utc)


scheduler.add_job(
    scheduler_jobs.setting_daily_cipher,
    'interval',
    seconds=10,
)
scheduler.start()
