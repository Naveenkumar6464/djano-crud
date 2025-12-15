import logging
from django.core.management.base import BaseCommand
from apscheduler.schedulers.background import BackgroundScheduler
from apscheduler.triggers.interval import IntervalTrigger
from django_apscheduler.jobstores import DjangoJobStore
from django_apscheduler.models import DjangoJobExecution
from django_apscheduler import util
from tasks.models import Task
from datetime import datetime, timedelta

logger = logging.getLogger(__name__)


def check_overdue_tasks():
    now = datetime.now()
    overdue_tasks = Task.objects.filter(
        due_date__lt=now,
        status__in=['pending', 'in_progress']
    )
    count = overdue_tasks.count()
    logger.info(f"Scheduler: Found {count} overdue tasks")
    print(f"[{now}] Scheduler check: {count} overdue tasks found")
    return count


def cleanup_old_jobs():
    DjangoJobExecution.objects.delete_old_job_executions(max_age=604800)
    logger.info("Scheduler: Cleaned up old job executions")


@util.close_old_connections
def scheduled_task():
    check_overdue_tasks()


class Command(BaseCommand):
    help = "Starts the APScheduler for periodic tasks"

    def handle(self, *args, **options):
        scheduler = BackgroundScheduler(timezone='UTC')
        scheduler.add_jobstore(DjangoJobStore(), "default")

        scheduler.add_job(
            scheduled_task,
            trigger=IntervalTrigger(minutes=5),
            id="check_overdue_tasks",
            max_instances=1,
            replace_existing=True,
            name="Check overdue tasks every 5 minutes"
        )

        scheduler.add_job(
            cleanup_old_jobs,
            trigger=IntervalTrigger(days=1),
            id="cleanup_old_jobs",
            max_instances=1,
            replace_existing=True,
            name="Cleanup old job executions daily"
        )

        try:
            self.stdout.write(self.style.SUCCESS("Starting scheduler..."))
            scheduler.start()
            self.stdout.write(self.style.SUCCESS("Scheduler started successfully!"))

            import time
            while True:
                time.sleep(1)
        except KeyboardInterrupt:
            self.stdout.write(self.style.WARNING("Stopping scheduler..."))
            scheduler.shutdown()
            self.stdout.write(self.style.SUCCESS("Scheduler stopped!"))
