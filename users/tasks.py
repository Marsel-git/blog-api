import logging

from celery import shared_task
from django.conf import settings
from django.core.mail import send_mail

logger = logging.getLogger(__name__)


@shared_task(ignore_result=True)
def send_welcome_email(email):
    send_mail(
        subject='Добро пожаловать!',
        message='Спасибо за регистрацию в Blog API.',
        from_email=settings.DEFAULT_FROM_EMAIL,
        recipient_list=[email],
        fail_silently=False,
    )


@shared_task(ignore_result=True)
def log_periodic_message():
    logger.info('Периодическая задача Celery Beat выполнена')
