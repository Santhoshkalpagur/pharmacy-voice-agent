import asyncio

from app.services.medicine_resolver import MedicineResolver


async def main():

    resolver = MedicineResolver()

    await resolver.load_cache()

    tests = [

        "Dollar 650",

        "Dolo 650",

        "Cal pole 650",

        "Croseen",

        "Azithrol 500",

    ]

    for test in tests:

        print("\nQuery:", test)

        result = resolver.resolve(test)

        if not result:

            print("No Match")

        elif isinstance(result, dict) and result.get("clarification"):

            print("Clarify Options:", result["options"])

        else:

            print("Auto-resolved to:", result["brand_name"])


asyncio.run(main())