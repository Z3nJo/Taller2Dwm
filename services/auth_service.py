from passlib.context import CryptContext
from repositories.usuario_repo import UsuarioRepository
from auth.jwt_handler import crear_token

repo = UsuarioRepository()
pwd = CryptContext(schemes=["bcrypt"], deprecated="auto")

async def registrar(usuario):
    data = usuario.dict(by_alias=True)
    data.pop("_id", None)  # 💥 elimina _id si viene como None
    data.pop("id", None)   # por si acaso el modelo usa ambos nombres
    return await repo.create(data)

async def login(correo: str, passw: str):
    user = await repo.query(correo)

    if not user or not pwd.verify(passw, user["passw"]):
        return {"error": "Credenciales inválidas"}

    token = crear_token({"id": str(user["_id"]), "rol": user["rol"]})
    return {"token": token, "rol": user["rol"]}