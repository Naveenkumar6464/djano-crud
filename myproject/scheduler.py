from apscheduler.schedulers.background import BackgroundScheduler
from apscheduler.triggers.interval import IntervalTrigger
from django_apscheduler.jobstores import DjangoJobStore
from django_apscheduler.models import DjangoJobExecution
from django_apscheduler import util
import logging

logger = logging.getLogger(__name__)


@util.close_old_connections
def sample_job():
    from tasks.models import Task
    from datetime import datetime

    now = datetime.now()
    overdue_count = Task.objects.filter(
        due_date__lt=now,
        status__in=['pending', 'in_progress']
    ).count()

    logger.info(f"Scheduled job executed: {overdue_count} overdue tasks found")
    print(f"[{now}] Automated check: {overdue_count} overdue tasks")


def start_scheduler():
    scheduler = BackgroundScheduler()
    scheduler.add_jobstore(DjangoJobStore(), "default")

    scheduler.add_job(
        sample_job,
        trigger=IntervalTrigger(minutes=10),
        id="sample_periodic_job",
        max_instances=1,
        replace_existing=True,
    )

    try:
        logger.info("Starting scheduler...")
        scheduler.start()
    except Exception as e:
        logger.error(f"Failed to start scheduler: {e}")
