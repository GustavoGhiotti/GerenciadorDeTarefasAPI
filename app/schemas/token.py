from pydantic import BaseModel

class Token(BaseModel):
    """Schema para o token de acesso."""
    access_token: str
    token_type: str = "bearer"
