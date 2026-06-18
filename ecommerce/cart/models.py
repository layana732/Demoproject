from django.contrib.auth.models import User
from django.db import models

from shop.models import Product


# Create your models here.
class Cart(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    quantity = models.IntegerField(default=0)
    date_added = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.user.username
    def subtotal(self):
        return self.quantity * self.product.price


class Order(models.Model):
    amount = models.IntegerField(default=0)
    order_id = models.CharField(max_length=100,default=0)
    order_date = models.DateTimeField(auto_now_add=True )
    payment_method = models.CharField(max_length=100,default='')
    address = models.TextField(default='')
    phone=models.IntegerField(default=0)
    is_ordered = models.BooleanField(default=False)
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    delivery_status = models.CharField(max_length=100,default='pending')
    def __str__(self):
        return self.order_id
class OrderItems(models.Model):
    order = models.ForeignKey(Order, on_delete=models.CASCADE,related_name='items')
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    quantity = models.IntegerField(default=0)
    def __str__(self):
        return self.order.order_id
