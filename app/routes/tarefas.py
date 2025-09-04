from fastapi import APIRouter, Depends, HTTPException
from typing import List
from sqlalchemy.orm import Session

from app import schemas, models
from app.servicos import servico_autenticacao
from app.db.session import SessaoLocal  # Importe a SessaoLocal

roteador = APIRouter(prefix="/tarefas", tags=["tarefas"])

@roteador.post("/", response_model=schemas.tarefa.TarefaResposta)
def criar_tarefa(
    dados: schemas.tarefa.TarefaCriacao,
    db: Session = Depends(servico_autenticacao.obter_sessao_db),
    usuario_atual: models.usuario.Usuario = Depends(servico_autenticacao.obter_usuario_atual)
):
    """Cria uma nova tarefa."""
    tarefa = models.tarefa.Tarefa(
        titulo=dados.titulo,
        descricao=dados.descricao,
        dono_id=usuario_atual.id
    )
    db.add(tarefa)
    db.commit()
    db.refresh(tarefa)
    return tarefa

@roteador.get("/", response_model=List[schemas.tarefa.TarefaResposta])
def listar_tarefas(
    db: Session = Depends(servico_autenticacao.obter_sessao_db),
    usuario_atual: models.usuario.Usuario = Depends(servico_autenticacao.obter_usuario_atual)
):
    """Lista todas as tarefas do usuário autenticado."""
    return db.query(models.tarefa.Tarefa).filter(models.tarefa.dono_id == usuario_atual.id).all()

@roteador.get("/{tarefa_id}", response_model=schemas.tarefa.TarefaResposta)
def obter_tarefa(
    tarefa_id: int,
    db: Session = Depends(servico_autenticacao.obter_sessao_db),
    usuario_atual: models.usuario.Usuario = Depends(servico_autenticacao.obter_usuario_atual)
):
    """Obtém uma tarefa específica."""
    tarefa = db.query(models.tarefa.Tarefa).filter(models.tarefa.id == tarefa_id, models.tarefa.dono_id == usuario_atual.id).first()
    if not tarefa:
        raise HTTPException(status_code=404, detail="Tarefa não encontrada")
    return tarefa

@roteador.put("/{tarefa_id}", response_model=schemas.tarefa.TarefaResposta)
def atualizar_tarefa(
    tarefa_id: int,
    dados: schemas.tarefa.TarefaCriacao,
    db: Session = Depends(servico_autenticacao.obter_sessao_db),
    usuario_atual: models.usuario.Usuario = Depends(servico_autenticacao.obter_usuario_atual)
):
    """Atualiza uma tarefa existente."""
    tarefa = db.query(models.tarefa.Tarefa).filter(models.tarefa.id == tarefa_id, models.tarefa.dono_id == usuario_atual.id).first()
    if not tarefa:
        raise HTTPException(status_code=404, detail="Tarefa não encontrada")

    tarefa.titulo = dados.titulo
    tarefa.descricao = dados.descricao

    db.commit()
    db.refresh(tarefa)
    return tarefa

@roteador.delete("/{tarefa_id}")
def remover_tarefa(
    tarefa_id: int,
    db: Session = Depends(servico_autenticacao.obter_sessao_db),
    usuario_atual: models.usuario.Usuario = Depends(servico_autenticacao.obter_usuario_atual)
):
    """Remove uma tarefa."""
    tarefa = db.query(models.tarefa.Tarefa).filter(models.tarefa.id == tarefa_id, models.tarefa.dono_id == usuario_atual.id).first()
    if not tarefa:
        raise HTTPException(status_code=404, detail="Tarefa não encontrada")
    db.delete(tarefa)
    db.commit()
    return {"detail": "Tarefa excluída"}
