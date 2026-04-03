from django.db import models

# Create your models here.
class Currency(models.Model):
    code = models.CharField(max_length=3, unique=True)
    name = models.CharField(max_length=100)

    class Meta:
        verbose_name_plural = 'Валютты'
        verbose_name = 'Валюта'

    def __str__(self):
        return self.code

class ExchangeRate(models.Model):
    base_currency = models.ForeignKey(Currency, on_delete=models.CASCADE,verbose_name="Исходная валюта", related_name="base_currency")
    target_currency = models.ForeignKey(Currency, on_delete=models.CASCADE,verbose_name="Целевая валюта", related_name="target_currency")
    rate = models.DecimalField(max_digits = 10, decimal_places = 2, verbose_name="Курс")

    class Meta:
        unique_together = ('base_currency', 'target_currency')

    def __str__(self):
        return f"{self.base_currency} - {self.target_currency} : {self.rate}"

