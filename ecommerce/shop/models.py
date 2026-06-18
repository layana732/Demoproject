from django.db import models

# Create your models here.
class Category(models.Model):
    name=models.CharField(max_length=100)
    image=models.ImageField(upload_to='shop',null=True,blank=True)
    description=models.TextField()
    def __str__(self):
        return self.name
class Product(models.Model):
    name=models.CharField(max_length=100)
    description=models.TextField()
    image=models.ImageField(upload_to='shop',null=True,blank=True)
    price=models.IntegerField()
    stock=models.IntegerField()
    available=models.BooleanField(default=True)
    category=models.ForeignKey(Category,on_delete=models.CASCADE,related_name='products')
    created=models.DateTimeField(auto_now_add=True)
    updated=models.DateTimeField(auto_now=True)
    def __str__(self):
        return self.name