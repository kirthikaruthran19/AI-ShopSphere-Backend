from rest_framework import status
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework.views import APIView

from .serializers import ChatRequestSerializer
from .services.chatbot_service import ChatbotService


class ChatAPIView(APIView):
    """
    AI-ShopSphere Chat API
    """

    permission_classes = [IsAuthenticated]

    def post(self, request):

        serializer = ChatRequestSerializer(data=request.data)

        if not serializer.is_valid():
            return Response(
                serializer.errors,
                status=status.HTTP_400_BAD_REQUEST,
            )

        message = serializer.validated_data["message"]

        response = ChatbotService.process_message(
    message,
    request.user,
)

        return Response(
            response,
            status=status.HTTP_200_OK,
        )