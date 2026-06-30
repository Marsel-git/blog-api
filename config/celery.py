import os
from datetime import timedelta

from celery import Celery

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')

app = Celery('config')
app.config_from_object('django.conf:settings', namespace='CELERY')
app.conf.broker_connection_max_retries = 0
app.autodiscover_tasks()

app.conf.beat_schedule = {
    'log-every-5-minutes': {
        'task': 'users.tasks.log_periodic_message',
        'schedule': timedelta(minutes=5),
    },
}
