import asyncio

from app.services.medicine_service import MedicineService


async def main():

    service = MedicineService()

    tests = [
        "Dolo",
        "Dolo 650",
        "Paracetamol",
        "Crocin",
        "Azithral"
    ]

    for test in tests:

        medicines = await service.search(test)

        print("=" * 60)
        print("Query:", test)

        if not medicines:
            print("No medicines found")
            continue

        for medicine in medicines:
            print(
                medicine["brand_name"],
                "|",
                medicine["manufacturer"]
            )


if __name__ == "__main__":
    asyncio.run(main())