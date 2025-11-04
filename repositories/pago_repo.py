from motor.motor_asyncio import AsyncIOMotorClient
from bson import ObjectId
from config import MONGO_URI

class PagoRepository:
    def __init__(self):
        client = AsyncIOMotorClient(MONGO_URI)
        self.db = client["tienda"]
        self.collection = self.db["pagos"]

    async def create(self, data: dict):
        result = await self.collection.insert_one(data)
        return str(result.inserted_id)

    async def get_all(self):
        pagos = await self.collection.find().to_list(None)
        for p in pagos:
            p["_id"] = str(p["_id"])
        return pagos

    async def get_by_usuario(self, idUsuario: str):
        pagos = await self.collection.find({"idUsuario": idUsuario}).to_list(None)
        for p in pagos:
            p["_id"] = str(p["_id"])
        return pagos

    async def update(self, id: str, data: dict):
        result = await self.collection.update_one({"_id": ObjectId(id)}, {"$set": data})
        return result.modified_count > 0

    async def delete(self, id: str):
        result = await self.collection.delete_one({"_id": ObjectId(id)})
        return result.deleted_count > 0