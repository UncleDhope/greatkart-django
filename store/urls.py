from django.urls import path
from . import views

urlpatterns = [
    path('', views.store, name='store'),
    # sorting items by slugs
    path('<slug:category_slug>/', views.store, name='products_by_category'),
    # displaying a single page for the products
    path('<slug:category_slug>/<slug:product_slug>/', views.product_detail, name='product_detail')
]
