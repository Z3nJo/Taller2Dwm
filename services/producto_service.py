from models.producto import Producto
from repositories.producto_repo import ProductoRepository
from bson import ObjectId

repo = ProductoRepository()

async def agregar(producto: Producto):
    return await repo.create(producto.dict())

async def listar():
    cursor = await repo.query({})
    productos = [p async for p in cursor]
    
    # Convertir _id a string
    for p in productos:
        if "_id" in p:
            p["_id"] = str(p["_id"])
    return productos

async def actualizar(id: str, producto: Producto):
    return await repo.update(id, producto.dict())

async def eliminar(id: str):
    return await repo.delete(id)
