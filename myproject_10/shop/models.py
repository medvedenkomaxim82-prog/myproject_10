from django.db import models

class Product(models.Model):
    name = models.CharField(max_length=100, verbose_name="Назва товару")
    description = models.TextField(verbose_name="Опис", blank=True)
    price = models.DecimalField(max_digits=8, decimal_places=2, verbose_name="Ціна")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Дата створення")
    new = models.BooleanField(default=False, verbose_name="Новий товар")

    def __str__(self):
        return self.name