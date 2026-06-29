from app.agents.planner_agent import PlannerAgent
from app.agents.executor_agent import ExecutorAgent
from app.agents.response_agent import ResponseAgent
from app.models.order_session import OrderSession


class VoicePipeline:

    def __init__(self):

        self.planner = PlannerAgent()

        self.executor = ExecutorAgent()

        self.responder = ResponseAgent()

        self.sessions = {}

    async def process(
        self,
        phone_number: str,
        transcript: str,
    ):

        if phone_number not in self.sessions:

            self.sessions[phone_number] = OrderSession(
                shop_id="SHOP001",
                phone_number=phone_number,
            )

        session = self.sessions[phone_number]

        actions = await self.planner.generate_actions(
            transcript,
            session,
        )

        results = await self.executor.execute(
            session,
            actions["actions"],
        )

        reply = self.responder.generate(results)

        return reply