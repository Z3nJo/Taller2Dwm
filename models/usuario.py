from pydantic import BaseModel, EmailStr, Field

class Usuario(BaseModel):
    id: str | None = Field(default=None, alias="_id")
    nombre: str
    correo: EmailStr
    passw: str
    perfil: str
    rol: str  # "cliente", "admin", "dueno", "despachador"