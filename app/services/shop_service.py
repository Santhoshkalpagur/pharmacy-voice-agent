from app.database.repositories.shops_repository import shoprepository


class ShopService:

    def __init__(self):
        self.repo = shoprepository()

    async def get_shop_by_phone(self, phone: str):
        return await self.repo.find_by_phone(phone)

    async def get_shop_by_id(self, shop_id: str):
        return await self.repo.find_by_shop_id(shop_id)