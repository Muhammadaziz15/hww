from django.urls import path
from rest_framework.routers import DefaultRouter
from .views import (
    ProductListView, ProductAPI, ModelProductAPI,
    ProductCreateView,
    ProductRetrieveView,
    ProductUpdateView,
    ProductDestroyView
)

router = DefaultRouter()
router.register("product-api", ModelProductAPI, basename='model-product')
router.register("product", ProductAPI, basename='product')

urlpatterns = [
    path('products/', ProductListView.as_view(), name='product-list'),
    path('products/create/', ProductCreateView.as_view(), name='product-create'),
    path('products/<int:pk>/', ProductRetrieveView.as_view(), name='product-detail'),
    path('products/<int:pk>/update/', ProductUpdateView.as_view(), name='product-update'),
    path('products/<int:pk>/delete/', ProductDestroyView.as_view(), name='product-delete'),
]


urlpatterns += router.urls