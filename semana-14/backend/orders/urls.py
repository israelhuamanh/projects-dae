"""URL routes for authentication and protected customer orders."""

from django.urls import path

from .views import LoginAPIView, LogoutAPIView, MeAPIView, OrderListCreateAPIView

urlpatterns = [
    path("auth/login/", LoginAPIView.as_view(), name="auth-login"),
    path("auth/me/", MeAPIView.as_view(), name="auth-me"),
    path("auth/logout/", LogoutAPIView.as_view(), name="auth-logout"),
    path("orders/", OrderListCreateAPIView.as_view(), name="order-list-create"),
]
