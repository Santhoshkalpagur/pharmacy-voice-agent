from app.services.llm.factory import get_llm
from app.database.repositories.medicines_repository import MedicineRepository


class PlannerAgent:

    def __init__(self):
        self.llm = get_llm()
        self.medicine_repo = MedicineRepository()

    async def generate_actions(self, message: str, session=None):
        candidate_medicines = await self.medicine_repo.search_candidates(message)
        return await self.llm.generate_actions(message, session, candidate_medicines)
