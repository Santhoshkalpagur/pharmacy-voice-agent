from app.database.mongodb import get_database
from app.models.shop import Shop

class shoprepository:
    def __init__(self):
        self.collection = get_database()["shops"]

    async def create_shop(self,shop: Shop):
        result = await self.collection.insert_one(shop.model_dump(mode="json"))
        return str(result.inserted_id)

    async def get_all_shops(self):
        return await self.collection.find().to_list(length=None)

    async def find_by_phone(self, phone: str):
        return await self.collection.find_one(
            {
                "phone": phone
            }
        )

    async def find_by_shop_id(self, shop_id: str):
        return await self.collection.find_one(
            {
                "shop_id": shop_id
            }
        )
        


