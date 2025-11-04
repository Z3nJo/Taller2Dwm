from models.pago import Pago
from repositories.pago_repo import PagoRepository

repo = PagoRepository()

async def crear_pago(pago: Pago):
    id_pago = await repo.create(pago.dict())
    return {"mensaje": "Pago creado correctamente", "id": id_pago}

async def listar_pagos():
    return await repo.get_all()

async def listar_por_usuario(idUsuario: str):
    return await repo.get_by_usuario(idUsuario)

async def actualizar_pago(id: str, data: dict):
    actualizado = await repo.update(id, data)
    if actualizado:
        return {"mensaje": "Pago actualizado correctamente"}
    return {"mensaje": "No se encontró el pago o no hubo cambios"}

async def eliminar_pago(id: str):
    eliminado = await repo.delete(id)
    if eliminado:
        return {"mensaje": "Pago eliminado correctamente"}
    return {"mensaje": "No se encontró el pago"}
