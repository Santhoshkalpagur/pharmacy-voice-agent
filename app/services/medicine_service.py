from app.database.repositories.medicines_repository import MedicineRepository
from app.utils.text_utils import normalize_text


class MedicineService:

    def __init__(self):
        self.repo = MedicineRepository()

    async def search(self, query: str):
        query = normalize_text(query)

        medicines = await self.repo.search(query)

        return medicines