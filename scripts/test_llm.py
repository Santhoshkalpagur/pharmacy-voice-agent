import asyncio

from app.models.order_session import OrderSession
from app.services.llm.factory import get_llm
from app.agents.executor import ActionExecutor
from app.services.conversation_service import ConversationService
from app.services.response_builder import ResponseBuilder


async def main():

    llm = get_llm()
    executor = ActionExecutor()
    builder = ResponseBuilder()

    session = OrderSession(
        shop_id="SHOP001",
        phone_number="+919876543210"
    )

    while True:

        prompt = input("You: ")

        if prompt == "exit":
            break

        ConversationService.add_user_message(session, prompt)

        response = await llm.generate_actions(prompt, session)

        print("\nActions:", response)

        results = await executor.execute(
            session,
            response["actions"]
        )

        print("\nResults:", results)

        reply = builder.build(results)

        ConversationService.add_assistant_message(session, reply)

        print("\nAI:", reply)

        print("\nSession:", session)

        print("-"*60)


if __name__ == "__main__":
    asyncio.run(main())