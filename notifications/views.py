from rest_framework import viewsets, permissions, status
from rest_framework.decorators import action
from rest_framework.response import Response

from .models import Notification
from .serializers import NotificationSerializer
from .permissions import IsNotificationOwner


class NotificationViewSet(viewsets.ModelViewSet):
    """
    Notification APIs
    """

    serializer_class = NotificationSerializer

    permission_classes = [
        permissions.IsAuthenticated,
        IsNotificationOwner,
    ]

    def get_queryset(self):

        return Notification.objects.filter(
            user=self.request.user
        )

    @action(
        detail=False,
        methods=["get"],
        url_path="unread",
    )
    def unread(self, request):

        notifications = self.get_queryset().filter(
            is_read=False
        )

        serializer = self.get_serializer(
            notifications,
            many=True,
        )

        return Response(serializer.data)

    @action(
        detail=False,
        methods=["get"],
        url_path="count",
    )
    def count(self, request):

        count = self.get_queryset().filter(
            is_read=False
        ).count()

        return Response({
            "count": count
        })

    @action(
        detail=True,
        methods=["patch"],
        url_path="read",
    )
    def mark_read(self, request, pk=None):

        notification = self.get_object()

        notification.is_read = True

        notification.save()

        return Response({
            "message": "Notification marked as read."
        })

    @action(
        detail=False,
        methods=["patch"],
        url_path="read-all",
    )
    def mark_all_read(self, request):

        self.get_queryset().filter(
            is_read=False
        ).update(
            is_read=True
        )

        return Response({
            "message": "All notifications marked as read."
        })

    @action(
        detail=False,
        methods=["delete"],
        url_path="clear",
    )
    def clear(self, request):

        self.get_queryset().delete()

        return Response(
            {
                "message": "All notifications deleted."
            },
            status=status.HTTP_204_NO_CONTENT,
        )