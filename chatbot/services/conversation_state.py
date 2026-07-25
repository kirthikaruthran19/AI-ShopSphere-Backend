class ConversationState:
    """
    Stores the pending follow-up field for each user.
    """

    _state = {}

    @classmethod
    def set_pending(cls, user_id, field):

        cls._state[user_id] = {
            "pending": field,
        }

    @classmethod
    def get_pending(cls, user_id):

        data = cls._state.get(user_id)

        if not data:
            return None

        return data.get("pending")

    @classmethod
    def clear(cls, user_id):

        cls._state.pop(user_id, None)