from models.usuario import Usuario
from repositories.usuario_repo import UsuarioRepository
from passlib.hash import bcrypt

repo = UsuarioRepository()

async def registrar(usuario: Usuario):
    # Verifica si el correo ya existe
    existe = await repo.query(usuario.correo)
    if existe:
        return {"status": "error", "msg": "Correo ya registrado"}

    # Hashea la contraseña antes de guardar
    usuario.passw = bcrypt.hash(usuario.passw)

    # Inserta limpiando valores None o sin definir
    data = usuario.dict(exclude_unset=True, exclude_none=True)
    uid = await repo.create(data)
    return {"status": "ok", "id": uid}


async def login(correo: str, passw: str):
    user = await repo.query(correo)
    if user and bcrypt.verify(passw, user["passw"]):
        return {
            "status": "ok",
            "usuario": user["nombre"],
            "perfil": user["perfil"],
            "rol": user.get("rol", "cliente")
        }
    return {"status": "error", "msg": "Credenciales inválidas"}