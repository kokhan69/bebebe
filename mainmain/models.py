from decimal import Decimal
from django.contrib.auth.models import AbstractUser
from django.db import models


class Owner(AbstractUser):
    patronymic = models.CharField("Отчество", max_length=50, blank=True)
    outstanding_debt = models.BooleanField("Задолженность", default=False)

    def __str__(self):
        full_name = f"{self.last_name} {self.first_name} {self.patronymic}".strip()
        return full_name if full_name else self.username

    class Meta:
        verbose_name = 'Владелец'
        verbose_name_plural = 'Владельцы'


class Car(models.Model):
    model = models.CharField("Модель", max_length=50)
    license_plate_number = models.CharField("Гос. номер", max_length=15)

    owner = models.ForeignKey(Owner, on_delete=models.CASCADE, verbose_name="Владелец", related_name="cars")

    def __str__(self):
        return f"{self.model} ({self.license_plate_number})"

    class Meta:
        verbose_name = "Автомобиль"
        verbose_name_plural = "Автомобили"


class ParkingSession(models.Model):
    entry_time = models.DateTimeField("Дата и время въезда", auto_now_add=True)
    exit_time = models.DateTimeField("Дата и время выезда", null=True, blank=True)
    price = models.DecimalField("Стоимость стоянки", max_digits=10, decimal_places=2, default=Decimal("0.00"))
    is_discount = models.BooleanField("Наличие скидки", default=False)
    is_paid = models.BooleanField("Оплачено", default=False)

    car = models.ForeignKey(Car, on_delete=models.CASCADE, verbose_name="Автомобиль", related_name="parking_sessions")

    def __str__(self):
        return f"Стоянка: {self.car} ({self.entry_time.strftime('%d.%m.%Y %H:%M')})"

    class Meta:
        verbose_name = "Запись о стоянке"
        verbose_name_plural = "Записи о стоянке"
