# pyrefly: ignore [missing-import]
from api.models import *
# pyrefly: ignore [missing-import]
from rest_framework import serializers
# pyrefly: ignore [missing-import]
from .models import *

class UserSerializer(serializers.ModelSerializer):
  class Meta:
    model = User
    fields = "__all__"

class CategorySerializer(serializers.ModelSerializer):
  class Meta:
    model = Category
    fields = "__all__"

class ProductSerializer(serializers.ModelSerializer):
  class Meta:
    model = Product
    fields = "__all__"

class CartSerializer(serializers.ModelSerializer):
  class Meta:
    model = Cart
    fields = "__all__"

class CartItemSerializer(serializers.ModelSerializer):
  class Meta:
    model = CartItem
    fields = "__all__"