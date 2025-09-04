from sqlalchemy import Column, Integer, String, Text, ForeignKey
from app.db.base import Base

class Tarefa(Base):
    """Modelo para a tabela de tarefas."""
    __tablename__ = "tarefas"
    id = Column(Integer, primary_key=True, index=True)
    titulo = Column(String, index=True, nullable=False)
    descricao = Column(Text, nullable=True)
    dono_id = Column(Integer, ForeignKey("usuarios.id"), nullable=False)
