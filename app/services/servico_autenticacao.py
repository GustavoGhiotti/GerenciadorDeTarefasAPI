from datetime import datetime, timedelta
from jose import jwt, JWTError
from passlib.context import CryptContext
from fastapi import HTTPException, status, Depends
from fastapi.security import OAuth2PasswordBearer
from sqlalchemy.orm import Session

from app.core.config import configuracoes
from app.db.session import SessaoLocal
from app.models.usuario import Usuario

contexto_pwd = CryptContext(schemes=["bcrypt"], deprecated="auto")
esquema_oauth2 = OAuth2PasswordBearer(tokenUrl="/api/v1/autenticacao/login")

def obter_sessao_db():
    """Retorna uma sessão do banco de dados."""
    db = SessaoLocal()
    try:
        yield db
    finally:
        db.close()

def verificar_senha(senha_plana, senha_hash):
    """Verifica se a senha em texto plano corresponde ao hash."""
    return contexto_pwd.verify(senha_plana, senha_hash)

def obter_hash_senha(senha):
    """Gera o hash da senha."""
    return contexto_pwd.hash(senha)

def criar_token_acesso(subject: str):
    """Cria um token JWT para o usuário."""
    expira = datetime.utcnow() + timedelta(minutes=configuracoes.tempo_expiracao_token_minutos)
    dados_para_codificar = {"exp": expira, "sub": subject}
    return jwt.encode(dados_para_codificar, configuracoes.chave_secreta, algorithm=configuracoes.algoritmo)

def obter_usuario_atual(token: str = Depends(esquema_oauth2), db: Session = Depends(obter_sessao_db)):
    """Obtém o usuário a partir do token JWT."""
    excecao_credenciais = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Não foi possível validar credenciais",
        headers={"WWW-Authenticate": "Bearer"},
    )
    try:
        payload = jwt.decode(token, configuracoes.chave_secreta, algorithms=[configuracoes.algoritmo])
        usuario_id: str = payload.get("sub")
        if not usuario_id:
            raise excecao_credenciais
    except JWTError:
        raise excecao_credenciais
    usuario = db.query(Usuario).get(int(usuario_id))
    if not usuario:
        raise excecao_credenciais
    return usuario
