from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app import schemas, models
from app.servicos import servico_autenticacao
from app.db.session import SessaoLocal  # Importe a SessaoLocal

roteador = APIRouter(prefix="/autenticacao", tags=["autenticacao"])

@roteador.post("/registro", response_model=schemas.usuario.UsuarioResposta)
def registrar_usuario(dados: schemas.usuario.UsuarioCriacao, db: Session = Depends(servico_autenticacao.obter_sessao_db)):
    """Registra um novo usuário."""
    if db.query(models.usuario.Usuario).filter_by(nome_usuario=dados.nome_usuario).first():
        raise HTTPException(status_code=400, detail="Usuário já existe")
    senha_hash = servico_autenticacao.obter_hash_senha(dados.senha)
    usuario = models.usuario.Usuario(
        nome_usuario=dados.nome_usuario,
        senha_hash=senha_hash
    )
    db.add(usuario)
    db.commit()
    db.refresh(usuario)
    return usuario

@roteador.post("/login", response_model=schemas.token.Token)
def login(dados: schemas.usuario.UsuarioCriacao, db: Session = Depends(servico_autenticacao.obter_sessao_db)):
    """Realiza o login de um usuário e retorna um token de acesso."""
    usuario = db.query(models.usuario.Usuario).filter_by(nome_usuario=dados.nome_usuario).first()
    if not usuario or not servico_autenticacao.verificar_senha(dados.senha, usuario.senha_hash):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Credenciais inválidas"
        )
    token = servico_autenticacao.criar_token_acesso(subject=str(usuario.id))
    return {"access_token": token}
