from sqlalchemy import Column, Integer, String
from app.db.base import Base

class Usuario(Base):
    """Modelo para a tabela de usuários."""
    __tablename__ = "usuarios"
    id = Column(Integer, primary_key=True, index=True)
    nome_usuario = Column(String, unique=True, index=True, nullable=False)
    senha_hash = Column(String, nullable=False)
