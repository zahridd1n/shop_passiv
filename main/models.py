from django.db import models

class Service(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField()
    image = models.ImageField(upload_to='services')


class Testimonial(models.Model):
    name = models.CharField(max_length=100)
    profession = models.CharField(max_length=100)
    mark = models.IntegerField()
    content = models.TextField()

class Category(models.Model):
    name = models.CharField(max_length=100)
    image = models.ImageField(upload_to='categories', null=True, blank=True)



class Product(models.Model):
    name = models.CharField(max_length=100)
    category = models.ForeignKey(Category, on_delete=models.CASCADE)
    image = models.ImageField(upload_to='products')
    image2 = models.ImageField(upload_to='products', null=True, blank=True)
    description = models.TextField()
    price = models.DecimalField(max_digits=10, decimal_places=2)
    discount = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True)
    is_discount = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    quantitiy = models.IntegerField(default=0)







