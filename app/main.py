import logging
from fastapi import FastAPI
from app.core.config import configuracoes
from app.db import base, sessao
from app.api.v1.roteador import roteador_api

# Configura o logger
logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")

# Cria as tabelas no banco de dados (apenas em desenvolvimento; use Alembic em produção)
base.Base.metadata.create_all(bind=sessao.engine)

app = FastAPI(
    title="GerenciadorDeTarefasAPI",
    version="1.0.0",
    openapi_url="/api/v1/openapi.json",
    docs_url="/api/v1/docs"
)

app.include_router(roteador_api, prefix="/api/v1")
