import asyncio
import random

from app.database.mongodb import get_database
from app.database.repositories.inventory_repository import InventoryRepository
from app.models.inventory import Inventory


async def seed():

    db = get_database()

    medicines = await db["medicines"].find().to_list(length=None)

    repo = InventoryRepository()

    await repo.delete_all()

    inventory = []

    for medicine in medicines:

        inventory.append(
            Inventory(
                medicine_code=medicine["medicine_code"],
                quantity=random.randint(50, 500),
                purchase_price=round(
                    medicine["selling_price"] * 0.8,
                    2
                ),
                selling_price=medicine["selling_price"],
                warehouse="Hyderabad",
                batch_number=f"BAT{random.randint(1000,9999)}",
                expiry_date="2028-12-31"
            )
        )

    await repo.insert_many(inventory)

    print(f"Inserted {len(inventory)} inventory records")


if __name__ == "__main__":
    asyncio.run(seed())