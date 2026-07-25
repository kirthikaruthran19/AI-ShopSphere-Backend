from chatbot.services.chat_memory import ChatMemory


class MemoryService:
    """
    Handles conversation reset and memory commands.
    """

    RESET_KEYWORDS = [
        "reset",
        "clear",
        "clear chat",
        "clear memory",
        "start over",
        "new search",
        "forget",
        "restart",
    ]

    @classmethod
    def detect_reset_intent(cls, message):

        message = message.lower()

        return any(
            keyword in message
            for keyword in cls.RESET_KEYWORDS
        )

    @classmethod
    def reset_memory(cls, user):

        if user and user.is_authenticated:
            ChatMemory.clear(user.id)

        return {
            "type": "text",
            "reply": (
                "I've cleared your previous shopping preferences. "
                "What would you like to look for now?"
            ),
        }