from pydantic import BaseModel

class TarefaBase(BaseModel):
    """Schema base para tarefas."""
    titulo: str
    descricao: str = None

class TarefaCriacao(TarefaBase):
    """Schema para criação de tarefas."""
    pass

class TarefaResposta(TarefaBase):
    """Schema para resposta de tarefas."""
    id: int
    dono_id: int

    class Config:
        orm_mode = True
