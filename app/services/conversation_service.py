from app.models.conversation import ConversationTurn


class ConversationService:

    @staticmethod
    def add_user_message(
        session,
        message,
    ):

        session.history.append(
            ConversationTurn(
                role="user",
                message=message,
            )
        )

    @staticmethod
    def add_assistant_message(
        session,
        message,
    ):

        session.history.append(
            ConversationTurn(
                role="assistant",
                message=message,
            )
        )
