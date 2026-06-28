from app.models.order_session import OrderSession
from app.services.order_service import OrderService


class ConversationAgent:

    def __init__(self):
        self.order_service = OrderService()

    async def process(
        self,
        session: OrderSession,
        intent: str,
        data: dict
    ):

        if intent == "ADD_ITEM":
            return await self.order_service.add_item(
                session=session,
                medicine_query=data["medicine"],
                quantity=data["quantity"]
            )

        elif intent == "REMOVE_ITEM":
            return await self.order_service.remove_item(
                session=session,
                medicine_code=data["medicine_code"]
            )

        elif intent == "UPDATE_QUANTITY":
            return await self.order_service.update_quantity(
                session=session,
                medicine_code=data["medicine_code"],
                quantity=data["quantity"]
            )

        elif intent == "SUMMARY":
            return await self.order_service.get_summary(session)

        elif intent == "CONFIRM":
            return await self.order_service.confirm_order(session)

        return {
            "success": False,
            "message": "Unknown intent"
        }