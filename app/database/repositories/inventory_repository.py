from app.database.mongodb import get_database
from app.models.inventory import Inventory


class InventoryRepository:

    def __init__(self):
        self.collection = get_database()["inventory"]

    async def delete_all(self):
        await self.collection.delete_many({})

    async def insert_many(self, inventory: list[Inventory]):
        docs = [i.model_dump(mode="json") for i in inventory]
        await self.collection.insert_many(docs)

    async def get_stock(self, medicine_code: str):
        return await self.collection.find_one(
            {
                "medicine_code": medicine_code
            }
        )