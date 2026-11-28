"""DRF views for JWT authentication (SimpleJWT) and owner-scoped customer orders."""

from django.shortcuts import get_object_or_404
from rest_framework import status
from rest_framework.permissions import AllowAny, IsAuthenticated
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework_simplejwt.authentication import JWTAuthentication
from rest_framework_simplejwt.serializers import TokenObtainPairSerializer
from rest_framework_simplejwt.views import TokenObtainPairView

from .models import Order
from .serializers import (
    InsufficientStockError,
    OrderCreateSerializer,
    OrderSerializer,
    UserSerializer,
)


class CustomTokenObtainPairSerializer(TokenObtainPairSerializer):
    """Extend SimpleJWT token response to include non-sensitive user identity."""

    def validate(self, attrs):
        data = super().validate(attrs)
        data["user"] = UserSerializer(self.user).data
        return data


class CustomTokenObtainPairView(TokenObtainPairView):
    """Issue JWT access + refresh tokens along with user profile."""

    authentication_classes = []
    permission_classes = [AllowAny]
    serializer_class = CustomTokenObtainPairSerializer


class MeAPIView(APIView):
    """Return the authenticated user's profile from the Bearer JWT."""

    authentication_classes = [JWTAuthentication]
    permission_classes = [IsAuthenticated]

    def get(self, request):
        return Response({"user": UserSerializer(request.user).data})


class OrderListCreateAPIView(APIView):
    """JWT-protected endpoint listing only the current user's orders and creating new ones."""

    authentication_classes = [JWTAuthentication]
    permission_classes = [IsAuthenticated]

    def get(self, request):
        orders = (
            Order.objects.filter(user=request.user)
            .prefetch_related("items__product")
            .order_by("-created_at", "-id")
        )
        return Response(OrderSerializer(orders, many=True).data, status=status.HTTP_200_OK)

    def post(self, request):
        serializer = OrderCreateSerializer(data=request.data, context={"request": request})
        serializer.is_valid(raise_exception=True)
        try:
            order = serializer.save()
        except InsufficientStockError as exc:
            return Response(
                {
                    "detail": exc.message,
                    "product_id": exc.product_id,
                    "available": exc.available,
                    "requested": exc.requested,
                },
                status=status.HTTP_409_CONFLICT,
            )
        order = Order.objects.prefetch_related("items__product").get(pk=order.pk)
        return Response(OrderSerializer(order).data, status=status.HTTP_201_CREATED)


class OrderDetailAPIView(APIView):
    """Owner-scoped order detail preventing IDOR: foreign orders return 404 Not Found."""

    authentication_classes = [JWTAuthentication]
    permission_classes = [IsAuthenticated]

    def get(self, request, pk):
        order = get_object_or_404(
            Order.objects.filter(user=request.user).prefetch_related("items__product"),
            pk=pk,
        )
        return Response(OrderSerializer(order).data, status=status.HTTP_200_OK)
