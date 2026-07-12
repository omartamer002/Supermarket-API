# pyrefly: ignore [missing-import]
from rest_framework import viewsets
# pyrefly: ignore [missing-import]
from .models import *
# pyrefly: ignore [missing-import]
from .serializers import *

class UserViewset(viewsets.ModelViewSet):
  queryset = User.objects.all()
  serializer_class = UserSerializer

class CategoryViewset(viewsets.ModelViewSet):
  queryset = Category.objects.all()
  serializer_class = CategorySerializer

class ProductViewset(viewsets.ModelViewSet):
  queryset = Product.objects.all()
  serializer_class = ProductSerializer

class CartViewset(viewsets.ModelViewSet):
  queryset = Cart.objects.all()
  serializer_class = CartSerializer

class CartItemViewset(viewsets.ModelViewSet):
  queryset = CartItem.objects.all()
  serializer_class = CartItemSerializer