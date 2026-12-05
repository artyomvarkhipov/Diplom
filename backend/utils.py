# Этап 5. 1. отправка писем при регистрации и подтверждении заказа

from django.conf import settings
from django.core.mail import send_mail
from backend.models import ConfirmEmailToken, User


def send_registration_email(user):
    token, created = ConfirmEmailToken.objects.get_or_create(user_id=user.id)
    send_mail(
        subject=f'Токен подтверждения регистрации для {user.email}',
        message=token.key,
        from_email=settings.DEFAULT_FROM_EMAIL,
        recipient_list=[user.email],
    )


def send_order_email(user_id):
    user = User.objects.get(id=user_id)
    send_mail(
        subject='Обновление статуса заказа',
        message='Заказ сформирован',
        from_email=settings.DEFAULT_FROM_EMAIL,
        recipient_list=[user.email],
    )
