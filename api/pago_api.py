from fastapi import APIRouter
from models.pago import Pago
import services.pago_service as service

router = APIRouter(prefix="/pago", tags=["Pagos"])

@router.post("/")
async def crear(pago: Pago):
    return await service.crear_pago(pago)

@router.get("/")
async def listar():
    return await service.listar_pagos()

@router.get("/{idUsuario}")
async def listar_por_usuario(idUsuario: str):
    return await service.listar_por_usuario(idUsuario)

@router.put("/{id}")
async def actualizar(id: str, data: dict):
    return await service.actualizar_pago(id, data)

@router.delete("/{id}")
async def eliminar(id: str):
    return await service.eliminar_pago(id)