from django.urls import path
from api.views import (
    ProductListAPIView,
    ProductDetailAPIView,
    CategoryListAPIView,
    CategoryDetailAPIView,
    CategoryProductsAPIView
)

urlpatterns = [
    path('api/products/', ProductListAPIView.as_view(), name='product-list'),
    path('api/products/<int:product_id>/', ProductDetailAPIView.as_view(), name='product-detail'),
    path('api/categories/', CategoryListAPIView.as_view(), name='category-list'),
    path('api/categories/<int:category_id>/', CategoryDetailAPIView.as_view(), name='category-detail'),
    path('api/categories/<int:category_id>/products/', CategoryProductsAPIView.as_view(), name='category-products'),
]
