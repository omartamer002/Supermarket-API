# pyrefly: ignore [missing-import]
from django.urls import path, include
# pyrefly: ignore [missing-import]
from rest_framework.routers import DefaultRouter
# pyrefly: ignore [missing-import]
from .views import UserViewset, CategoryViewset, ProductViewset, CartViewset, CartItemViewset


router = DefaultRouter()
#Registering router
router.register(r"users", UserViewset)
router.register(r"categories", CategoryViewset)
router.register(r"products", ProductViewset)
router.register(r"carts", CartViewset)
router.register(r"cartitems", CartItemViewset)

urlpatterns = [
    path('', include(router.urls)),
]
