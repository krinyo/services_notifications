# models.py
from django.db import models
from django.utils import timezone

class Order(models.Model):
    external_order_id = models.CharField(max_length=50, unique=True)
    customer_name = models.CharField(max_length=255)
    phone = models.CharField(max_length=50)
    delivery_method = models.CharField(max_length=255)

    order_status = models.CharField(max_length=255, null=True)
    full_response = models.TextField(null=True)
    #delivery_address = models.TextField()
    #delivery_zip = models.CharField(max_length=20)
    #delivery_point = models.CharField(max_length=20, blank=True, null=True)
    #amount = models.DecimalField(max_digits=10, decimal_places=2)
    #date_created = models.DateTimeField(default=timezone.now)
    def __str__(self):
        return f'Заказ {self.customer_name}            |{self.phone} |     {self.order_status}|       {self.delivery_method}'
    class Meta:
        verbose_name_plural = "Заказы"

from django.core.exceptions import ValidationError

class SingletonModel(models.Model):
    class Meta:
        abstract = True

    def save(self, *args, **kwargs):
        if self.__class__.objects.exists() and not self.pk:
            raise ValidationError(f"Можно создать только один экземпляр {self.__class__.__name__}")
        return super().save(*args, **kwargs)

    @classmethod
    def get_instance(cls):
        return cls.objects.first()


class CDEKSettings(SingletonModel):
    auth_url = models.CharField(max_length=255, default="https://api.cdek.ru/v2/")
    client_id = models.CharField(max_length=255)
    client_secret = models.CharField(max_length=255)

    def __str__(self):
        return "Настройки CDEK"
    class Meta:
        verbose_name_plural = "Настройки CDEK"

class RussianPostSettings(SingletonModel):
    login = models.CharField(max_length=255)
    password = models.CharField(max_length=255)

    def __str__(self):
        return "Настройки Почты России"
    class Meta:
        verbose_name_plural = "Настройки Почты России"

class BoxberrySettings(SingletonModel):
    token = models.CharField(max_length=255)

    def __str__(self):
        return "Настройки Boxberry"
    class Meta:
        verbose_name_plural = "Настройки Boxberry"