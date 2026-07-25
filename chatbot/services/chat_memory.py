class ChatMemory:
    """
    Stores the latest shopping context for each user.
    """

    _memory = {}

    @classmethod
    def save(cls, user_id, filters):
        cls._memory[user_id] = filters

    @classmethod
    def get(cls, user_id):
        return cls._memory.get(user_id)

    @classmethod
    def clear(cls, user_id):
        cls._memory.pop(user_id, None)

    @classmethod
    def merge(cls, old_filters, new_filters):
        """
        Merge previous filters with new filters.
        New values override old ones only if they are not empty.
        """

        if not old_filters:
            return new_filters

        merged = old_filters.copy()

        for key, value in new_filters.items():

            if value not in [None, "", []]:
                merged[key] = value

        return merged