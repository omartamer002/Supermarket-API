from api.models import CartItem, Cart, Product, Category, User
# pyrefly: ignore [missing-import]
from django.contrib import admin
# Register your models here.
admin.site.register(User)
admin.site.register(Category)
admin.site.register(Product)
admin.site.register(Cart)
admin.site.register(CartItem)
