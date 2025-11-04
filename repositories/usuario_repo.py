from config import db
from repositories.icrud import ICRUD
from bson import ObjectId

def serialize_doc(doc):
    if not doc:
        return None
    doc["_id"] = str(doc["_id"])
    return doc

class UsuarioRepository(ICRUD):

    def __init__(self):
        self.collection = db["usuarios"]

    async def create(self, usuario):
        result = await self.collection.insert_one(usuario)
        return str(result.inserted_id)

    async def get(self, id):
        doc = await self.collection.find_one({"_id": ObjectId(id)})
        return serialize_doc(doc)

    async def query(self, correo):
        doc = await self.collection.find_one({"correo": correo})
        return serialize_doc(doc)

    async def update(self, id, data):
        await self.collection.update_one({"_id": ObjectId(id)}, {"$set": data})
        return True

    async def delete(self, id):
        await self.collection.delete_one({"_id": ObjectId(id)})
        return True