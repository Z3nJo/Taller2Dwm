from fastapi import APIRouter
from models.usuario import Usuario
from services.auth_service import registrar, login  # asegúrate de la ruta correcta

router = APIRouter(prefix="/auth", tags=["Autenticación"])

@router.post("/register")
async def registrar_usuario(usuario: Usuario):
    return await registrar(usuario)

@router.post("/login")
async def iniciar_sesion(correo: str, passw: str):
    return await login(correo, passw)
