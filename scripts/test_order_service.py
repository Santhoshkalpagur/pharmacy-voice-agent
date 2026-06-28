import asyncio

from app.models.order_session import OrderSession
from app.services.order_service import OrderService


async def main():

    session = OrderSession(
        shop_id="SHOP001",
        phone_number="+919876543210"
    )

    service = OrderService()

    await service.add_item(session, "Dolo 650", 8)
    await service.add_item(session, "Crocin 650", 2)
    await service.add_item(session, "Calpol 250 ", 1)



    print("\n------ INITIAL ------")
    print(await service.get_summary(session))

    await service.update_quantity(
        session,
        "MED000002",
        20
    )

    print("\n------ UPDATED ------")
    print(await service.get_summary(session))

    await service.remove_item(
        session,
        "MED000004"
    )

    print("\n------ REMOVED ------")
    print(await service.get_summary(session))

    order_id = await service.confirm_order(session)

    print("\nOrder Created:", order_id)


if __name__ == "__main__":
    asyncio.run(main())