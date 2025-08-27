from django.urls import path, include



# from rest_framework.authtoken import views

from api import views

urlpatterns = [
    path('', views.home, name="home"),
    path('category/', include('api.category.urls')),
    path('product/', include('api.product.urls')),
    path('user/', include('api.user.urls')),
    path('order/', include('api.order.urls')),
    path('cart/', include('api.cart.urls')),
    path('payment/', include('api.payment.urls')),
    path('wishlist/', include('api.wishlist.urls')),
    path('notifications/', include('api.notifications.urls')),
    path('discounts/', include('api.discounts.urls')),
    path('payment/', include('api.payment.urls')),
    path('reviews/', include('api.reviews.urls')),
    path('shipping/', include('api.shipping.urls')),
]