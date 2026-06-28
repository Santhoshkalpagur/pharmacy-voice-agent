import asyncio

from app.database.repositories.shops_repository import shoprepository
from app.models.shop import ( Shop,Address,ContactPerson,BusinessDetails )

async def seed():

    repo = shoprepository()

    shop = Shop(
        shop_id="SHOP001",
        shop_name="Sri Sai Medical & General Stores",
        owner_name="Ramesh Kumar",
        phone="+919876543210",
        email="srisaimedicals@gmail.com",

        address=Address(
            door_no="1-98/4",
            street="Madhapur",
            city="Hyderabad",
            state="Telangana",
            pincode="500081"
        ),

        contact_person=ContactPerson(
            name="Ramesh Kumar",
            mobile="+919876543210"
        ),

        business=BusinessDetails(
            gstin="36ABCDE1234F1Z5",
            drug_license="TS-DRUG-001",
            credit_limit=100000,
            payment_terms_days=30
        ),

        preferred_language="Telugu"
    )

    shop_id= await repo.create_shop(shop)

    print("Successfully created shop with ID: %s" %shop_id)


if __name__ == "__main__":
    asyncio.run(seed())
