from accounts.models import UserProfile
from accounts.serializers import UserProfileSerializer


class ProfileService:
    """
    Handles chatbot profile requests.
    """

    PROFILE_KEYWORDS = [
        "profile",
        "my profile",
        "show profile",
        "view profile",
        "account",
        "my account",
        "who am i",
        "profile details",
    ]

    @classmethod
    def detect_profile_intent(cls, message):

        message = message.lower()

        return any(
            keyword in message
            for keyword in cls.PROFILE_KEYWORDS
        )

    @classmethod
    def get_profile(cls, user):

        if not user or not user.is_authenticated:

            return {
                "type": "text",
                "reply": "Please login to view your profile.",
            }

        try:

            profile = UserProfile.objects.get(user=user)

        except UserProfile.DoesNotExist:

            return {
                "type": "text",
                "reply": "Profile not found.",
            }

        serializer = UserProfileSerializer(profile)

        return {
            "type": "profile",
            "reply": "Here are your profile details.",
            "data": serializer.data,
        }