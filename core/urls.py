# core/urls.py

from django.urls import path
from .views import tilda_webhook

urlpatterns = [
    path('tilda/webhook/', tilda_webhook, name='tilda_webhook'),
]
