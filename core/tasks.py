# main_app/tasks.py

from celery import shared_task

from celery import shared_task
from .models import Order
from django.utils import timezone
import random
import requests
from typing import Optional
from .models import CDEKSettings, BoxberrySettings

@shared_task
def sync_orders_from_tilda():
    print("Syncing orders")
    


@shared_task
def get_cdek_order_status():
    orders = Order.objects.filter(delivery_method='Доставка СДЭК')
    for o in orders:
        res = get_cdek_order(o.external_order_id)
        o.order_status = res
        o.save()
        print(res)

@shared_task
def get_boxberry_order_status():
    orders = Order.objects.filter(delivery_method='Доставка Boxberry')
    for o in orders:
        res = get_boxberry_order(o.external_order_id)
        o.order_status = res
        o.save()
        print(res)

@shared_task
def check_order_statuses():
    print("Checking delivery statuses...")

@shared_task
def notify_users_about_orders():
    print("Notifying users...")

def get_pochta_order(number):
    pass

def get_boxberry_order(number):
    settings = BoxberrySettings.get_instance()
    if settings:
        token = settings.token
    response = requests.get(f"https://api.boxberry.ru/json.php?method=ListStatuses&token={token}&ImId={number}")
    data = response.json()
    if data and isinstance(data, list) and len(data) > 0:
        return data[-1]["Name"], data[-1]["Date"]
    return None, None


def get_cdek_order(im_number):
    # Получить настройки CDEK
    settings = CDEKSettings.get_instance()
    if settings:
        client_id = settings.client_id
        client_secret = settings.client_secret
        auth_url = f"{settings.auth_url}oauth/token"
    
    auth_payload = {
        "grant_type": "client_credentials",
        "client_id": client_id,
        "client_secret": client_secret,
    }
    headers = {"Content-Type": "application/x-www-form-urlencoded"}

    auth_response = requests.post(auth_url, data=auth_payload, headers=headers)
    if auth_response.status_code != 200:
        print("Ошибка авторизации в СДЭК:", auth_response.text)
        return None

    token = auth_response.json().get("access_token")
    if not token:
        print("Не получен токен от СДЭК")
        return None

    # Запрос статуса заказа
    status_url = f"https://api.cdek.ru/v2/orders?im_number={im_number}"
    headers = {"Authorization": f"Bearer {token}"}

    status_response = requests.get(status_url, headers=headers)
    if status_response.status_code != 200:
        print("Ошибка при получении статуса заказа:", status_response.text)
        return None

    data = status_response.json()
    if not data.get("entity"):
        print("Заказ не найден в СДЭК")
        return None

    return data["entity"]["statuses"][-1]["name"]