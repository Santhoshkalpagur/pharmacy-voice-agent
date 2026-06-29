from app.database.mongodb import get_database
from app.models.medicine import Medicine


class MedicineRepository:

    def __init__(self):
        self.collection = get_database()["medicines"]

    async def delete_all(self):
        await self.collection.delete_many({})

    async def insert_many(self, medicines: list[Medicine]):
        docs = [m.model_dump(mode="json") for m in medicines]
        result = await self.collection.insert_many(docs)
        return len(result.inserted_ids)

    async def create_indexes(self):
        await self.collection.create_index("medicine_code", unique=True)
        await self.collection.create_index("brand_name")
        await self.collection.create_index("generic_name")
        await self.collection.create_index("aliases")
        await self.collection.create_index("search_text")

    async def search(self, query: str):
        results = await self.collection.find(
            {
                "search_text": {
                    "$regex": query,
                    "$options": "i"
                }
            }
        ).to_list(length=10)
        for doc in results:
            if "_id" in doc:
                doc["_id"] = str(doc["_id"])
        return results

    async def get_all(self):
        results = await self.collection.find().to_list(length=None)
        for doc in results:
            if "_id" in doc:
                doc["_id"] = str(doc["_id"])
        return results

    async def find_by_brand_name(self, brand_name: str):
        doc = await self.collection.find_one({"brand_name": brand_name})
        if doc and "_id" in doc:
            doc["_id"] = str(doc["_id"])
        return doc

    _resolver = None

    async def search_candidates(self, query: str, limit: int = 5):
        from app.services.medicine_resolver import MedicineResolver
        if MedicineRepository._resolver is None:
            MedicineRepository._resolver = MedicineResolver()
            await MedicineRepository._resolver.load_cache()
        return MedicineRepository._resolver.get_candidates(query)[:limit]