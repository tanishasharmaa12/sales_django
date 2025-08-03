from django.db import models
from customer.models import Customer

class Product(models.Model):
    name = models.CharField(max_length=100)
    price = models.FloatField()


class Order(models.Model):
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    quantity = models.PositiveIntegerField(default=1)


class Bill(models.Model):
    customer = models.ForeignKey(Customer, on_delete=models.CASCADE)
    orders = models.ManyToManyField(Order)
    date = models.DateTimeField(auto_now_add=True)

