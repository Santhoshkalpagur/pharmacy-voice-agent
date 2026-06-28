import asyncio

from app.models.order_session import OrderSession
from app.agents.planner_agent import PlannerAgent
from app.agents.executor_agent import ExecutorAgent
from app.agents.response_agent import ResponseAgent
from app.services.conversation_service import ConversationService


async def main():

    planner = PlannerAgent()
    executor = ExecutorAgent()
    responder = ResponseAgent()

    session = OrderSession(
        shop_id="SHOP001",
        phone_number="+919876543210"
    )

    while True:

        prompt = input("You: ")

        if prompt == "exit":
            break

        ConversationService.add_user_message(session, prompt)

        response = await planner.generate_actions(prompt, session)

        print("\nActions:", response)

        results = await executor.execute(
            session,
            response["actions"]
        )

        print("\nResults:", results)

        reply = responder.build(results)

        ConversationService.add_assistant_message(session, reply)

        print("\nAI:", reply)

        print("\nSession:", session)

        print("-"*60)


if __name__ == "__main__":
    asyncio.run(main())