"""URL routes for SimpleJWT token obtain/refresh, user identity, and owner-scoped orders."""

from django.urls import path
from rest_framework_simplejwt.views import TokenRefreshView

from .views import (
    CustomTokenObtainPairView,
    MeAPIView,
    OrderDetailAPIView,
    OrderListCreateAPIView,
)

urlpatterns = [
    path("auth/token/", CustomTokenObtainPairView.as_view(), name="token-obtain-pair"),
    path("auth/token/refresh/", TokenRefreshView.as_view(), name="token-refresh"),
    path("auth/me/", MeAPIView.as_view(), name="auth-me"),
    path("orders/", OrderListCreateAPIView.as_view(), name="order-list-create"),
    path("orders/<int:pk>/", OrderDetailAPIView.as_view(), name="order-detail"),
]
