from rest_framework.permissions import BasePermission


class IsNotificationOwner(BasePermission):
    """
    Allow only the owner of the notification.
    """

    def has_object_permission(self, request, view, obj):

        return obj.user == request.user