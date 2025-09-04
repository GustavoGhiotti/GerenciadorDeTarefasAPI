from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from app.core.config import configuracoes

engine = create_engine(
    configuracoes.url_banco_de_dados,
    echo=True,
    pool_pre_ping=True
)
SessaoLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
