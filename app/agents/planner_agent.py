from app.services.llm.factory import get_llm


class PlannerAgent:

    def __init__(self):
        self.llm = get_llm()

    async def generate_actions(self, message: str, session=None):
        return await self.llm.generate_actions(message, session)
