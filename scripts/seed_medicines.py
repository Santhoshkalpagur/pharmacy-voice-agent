import asyncio
import pandas as pd

from app.models.medicine import Medicine,Pack
from app.database.repositories.medicines_repository import MedicineRepository
from app.utils.text_utils import normalize_text

def safe_str(value):
    return "" if pd.isna(value) else str(value).strip()

async def seed():

    repo = MedicineRepository()

    print("Deleting existing medicines...")
    await repo.delete_all()

    df = pd.read_csv("data/medicines.csv").fillna("")

    medicines = []

    for _, row in df.iterrows():

        aliases = []

        if pd.notna(row["aliases"]):
            aliases = [
                alias.strip()
                for alias in str(row["aliases"]).split("|")
            ]
            
        brand_val = safe_str(row["brand_name"])
        generic_val = safe_str(row["generic_name"])
        search_str = f"{brand_val} {generic_val} {' '.join(aliases)}"

        medicine = Medicine(
            medicine_code=safe_str(row["medicine_code"]),
            brand_name=brand_val,
            generic_name=generic_val,
            manufacturer=safe_str(row["manufacturer"]),
            strength=safe_str(row["strength"]),
            dosage_form=safe_str(row["dosage_form"]),

            pack=Pack(
                quantity=int(row["pack_quantity"]),
                unit=row["pack_unit"],
                sales_unit=row["sales_unit"]
            ),
            category=safe_str(row["category"]),
            schedule_type=safe_str(row["schedule_type"]),
            mrp=float(row["mrp"]),
            selling_price=float(row["selling_price"]),
            gst=float(row["gst"]),  
            aliases=aliases,
            search_terms=[],
            search_text=normalize_text(search_str)
        )
        medicines.append(medicine)

    count = await repo.insert_many(medicines)

    await repo.create_indexes()

    print(f"[OK] Inserted {count} medicines")
    print("[OK] Indexes created")


if __name__ == "__main__":
    asyncio.run(seed())