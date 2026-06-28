from app.services.llm.factory import get_llm


class ResponseGenerator:

    def __init__(self):
        self.llm = get_llm()

    async def generate(
        self,
        session,
        execution_results,
    ):
        pass
