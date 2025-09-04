from pydantic import BaseModel

class UsuarioCriacao(BaseModel):
    """Schema para criação de usuário."""
    nome_usuario: str
    senha: str

class UsuarioResposta(BaseModel):
    """Schema para resposta de usuário."""
    id: int
    nome_usuario: str

    class Config:
        orm_mode = True
