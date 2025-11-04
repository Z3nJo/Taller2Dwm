from models.pedido import Pedido
from repositories.pedido_repo import PedidoRepository
from repositories.carrito_repo import CarritoRepository

repo = PedidoRepository()
carrito_repo = CarritoRepository()

async def confirmar(idUsuario: str, total: float):
    carrito = await carrito_repo.obtener(idUsuario)
    pedido = Pedido(idUsuario=idUsuario, total=total).dict()
    idPedido = await repo.create(pedido)
    await carrito_repo.actualizar(idUsuario, {"idUsuario": idUsuario, "items": []})
    return {"pedido": idPedido, "estado": "confirmado"}

async def listar_por_usuario(idUsuario: str):
    pedidos = await repo.query({"idUsuario": idUsuario})
    return pedidos  # ← ya no usamos 'async for', repo devuelve una lista

async def actualizar(id: str, data: dict):
    actualizado = await repo.update(id, data)
    if actualizado:
        return {"mensaje": "Pedido actualizado correctamente"}
    return {"mensaje": "No se encontró el pedido o no hubo cambios"}

async def eliminar(id: str):
    eliminado = await repo.delete(id)
    if eliminado:
        return {"mensaje": "Pedido eliminado correctamente"}
    return {"mensaje": "No se encontró el pedido"}