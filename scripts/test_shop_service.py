import asyncio

from app.services.shop_service import ShopService


async def main():

    service = ShopService()

    shop = await service.get_shop_by_phone("+919876543210")

    if shop:
        print(shop["shop_name"])
    else:
        print("Shop not found")


if __name__ == "__main__":
    asyncio.run(main())