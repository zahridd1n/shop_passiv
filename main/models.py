from django.db import models
from django.contrib.auth.models import AbstractUser

class User(AbstractUser):
    phone = models.CharField(max_length=13)
    address = models.CharField(max_length=100)
    city = models.CharField(max_length=100)
    photo = models.ImageField(upload_to='users', null=True, blank=True)

    class Meta(AbstractUser.Meta):
        swappable = "AUTH_USER_MODEL"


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



class Wishlist(models.Model):
    product  = models.ForeignKey(Product, on_delete=models.CASCADE)
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    data = models.DateTimeField(auto_now_add=True)


CART_STATUS = (
    ('0', 'faol'),
    ('1', "yig'ilmoqda"),
    ('2', "yo'lda"),
    ('3', 'yetkazilgan'),
    ('4', 'qaytarilgan')
)

class Cart(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    status = models.CharField(max_length=1, choices=CART_STATUS, default='0')
    date = models.DateTimeField(auto_now_add=True)


class CartProduct(models.Model):
    cart = models.ForeignKey(Cart, on_delete=models.CASCADE)
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    count = models.IntegerField()

    def __str__(self):
        return f'{self.product.name} - {self.count}'

    @property
    def total(self):
        if self.product.is_discount:
            return self.product.discount * self.count
        else:
            return self.product.price * self.count