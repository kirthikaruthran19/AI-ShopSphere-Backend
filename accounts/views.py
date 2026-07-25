from django.contrib.auth.models import User

from rest_framework import generics, permissions
from rest_framework.permissions import IsAuthenticated
from rest_framework.views import APIView

from common.api_response import success_response
from django.contrib.auth import update_session_auth_hash
from rest_framework import status
from rest_framework.response import Response

from .serializers import (
    RegisterSerializer,
    UserProfileSerializer,
    ChangePasswordSerializer,
)

from notifications.services import create_notification

from .serializers import (
    RegisterSerializer,
    UserProfileSerializer,
)


class RegisterView(generics.CreateAPIView):
    """
    Register New User
    """

    queryset = User.objects.all()
    serializer_class = RegisterSerializer
    permission_classes = [permissions.AllowAny]

    def create(self, request, *args, **kwargs):

        serializer = self.get_serializer(data=request.data)

        serializer.is_valid(raise_exception=True)

        user = serializer.save()

        create_notification(
            user=user,
            title="Welcome to AI-ShopSphere",
            message=(
                "Your account has been created successfully. "
                "Welcome to AI-ShopSphere! Start exploring our latest products."
            ),
            notification_type="account",
        )

        return success_response(
            message="Registration successful.",
        )


class HealthCheckView(APIView):
    """
    Check Backend Status
    """

    permission_classes = [permissions.AllowAny]

    def get(self, request):
        return success_response(
            data={
                "version": "1.0.0"
            },
            message="Backend is running successfully!"
        )


class UserProfileView(APIView):

    permission_classes = [IsAuthenticated]

    def get(self, request):

        serializer = UserProfileSerializer(
            request.user.profile
        )

        return success_response(
            data=serializer.data,
            message="Profile fetched successfully.",
        )

    def put(self, request):

        serializer = UserProfileSerializer(
            request.user.profile,
            data=request.data,
            partial=True,
        )

        serializer.is_valid(
            raise_exception=True
        )

        serializer.save()

        create_notification(
            user=request.user,
            title="Profile Updated",
            message=(
                "Your profile information has been updated successfully."
            ),
            notification_type="account",
        )

        return success_response(
            data=serializer.data,
            message="Profile updated successfully.",
        )

class ChangePasswordView(APIView):

    permission_classes = [IsAuthenticated]

    def post(self, request):

        serializer = ChangePasswordSerializer(
            data=request.data
        )

        serializer.is_valid(
            raise_exception=True
        )

        user = request.user

        if not user.check_password(
            serializer.validated_data["old_password"]
        ):

            return Response(
                {
                    "old_password":
                    "Current password is incorrect."
                },
                status=status.HTTP_400_BAD_REQUEST,
            )

        user.set_password(
            serializer.validated_data["new_password"]
        )

        user.save()

        update_session_auth_hash(
            request,
            user,
        )

        create_notification(
            user=user,
            title="Password Changed",
            message=(
                "Your account password has been changed successfully."
            ),
            notification_type="account",
        )

        return success_response(
            message="Password updated successfully."
        )    