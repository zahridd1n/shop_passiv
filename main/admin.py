from django.contrib import admin
from . import models
admin.site.register(models.User)
admin.site.register(models.Category)
admin.site.register(models.Product)
admin.site.register(models.Service)
admin.site.register(models.Testimonial)
admin.site.register(models.Cart)
admin.site.register(models.CartProduct)
admin.site.register(models.Wishlist)
