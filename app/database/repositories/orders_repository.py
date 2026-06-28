from app.database.mongodb import get_database


class OrderRepository:

    def __init__(self):
        self.collection = get_database()["orders"]

    async def create_order(self, order: dict):
        result = await self.collection.insert_one(order)
        return str(result.inserted_id)