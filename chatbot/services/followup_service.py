from chatbot.services.conversation_state import ConversationState


class FollowUpService:
    """
    Determines whether the chatbot should ask a follow-up question.
    """

    @classmethod
    def get_followup(cls, filters, user=None):

        followup = None

        if not filters.get("category"):

            followup = {
                "required": True,
                "field": "category",
                "reply": (
                    "Which category are you looking for?\n\n"
                    "• Mobiles\n"
                    "• Laptops\n"
                    "• Audio\n"
                    "• Cameras\n"
                    "• Accessories"
                ),
            }

        elif not filters.get("budget"):

            followup = {
                "required": True,
                "field": "budget",
                "reply": (
                    "What's your budget?"
                ),
            }

        else:

            return {
                "required": False,
            }

        # Save pending follow-up field
        if (
            user
            and user.is_authenticated
            and followup is not None
        ):
            ConversationState.set_pending(
                user.id,
                followup["field"],
            )

        return followup