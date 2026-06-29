from app.services.llm.factory import get_llm
from app.database.repositories.medicines_repository import MedicineRepository


class PlannerAgent:

    def __init__(self):
        self.llm = get_llm()
        self.medicine_repo = MedicineRepository()

    async def generate_actions(self, message: str, session=None):
        import re
        has_numbers = len(re.findall(r'\b\d+\b', message)) > 0

        if has_numbers:
            candidate_medicines = await self.medicine_repo.search_candidates(message)
        else:
            candidate_medicines = []

        return await self.llm.generate_actions(message, session, candidate_medicines)
