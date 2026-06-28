import asyncio

from app.agents.conversation_agent import ConversationAgent
from app.models.order_session import OrderSession


async def main():

    agent = ConversationAgent()

    session = OrderSession(
        shop_id="SHOP001",
        phone_number="+919876543210"
    )

    print(
        await agent.process(
            session,
            "ADD_ITEM",
            {
                "medicine": "Dolo 650",
                "quantity": 10
            }
        )
    )

    print(
        await agent.process(
            session,
            "ADD_ITEM",
            {
                "medicine": "Crocin 650",
                "quantity": 5
            }
        )
    )

    print(
        await agent.process(
            session,
            "SUMMARY",
            {}
        )
    )


if __name__ == "__main__":
    asyncio.run(main())
    