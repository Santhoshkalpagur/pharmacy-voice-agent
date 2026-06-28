from app.database.repositories.inventory_repository import InventoryRepository
from app.services.medicine_service import MedicineService


class InventoryService:

    def __init__(self):
        self.repo = InventoryRepository()
        self.medicine_service = MedicineService()

    async def check_stock(self, medicine_code: str):

        stock = await self.repo.get_stock(medicine_code)

        if not stock:
            return None

        return stock

    async def check_availability(
        self,
        medicine_query: str
    ):

        medicines = await self.medicine_service.search(
            medicine_query
        )

        available = []

        for medicine in medicines:

            stock = await self.repo.get_stock(
                medicine["medicine_code"]
            )

            if stock:

                available.append(
                    {
                        "medicine": medicine["brand_name"],
                        "stock": stock["quantity"],
                        "sales_unit": medicine["pack"]["sales_unit"]
                    }
                )

        return available