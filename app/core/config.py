from pydantic import BaseSettings, AnyUrl

class Configuracoes(BaseSettings):
    """Configurações da aplicação."""
    url_banco_de_dados: AnyUrl
    chave_secreta: str
    algoritmo: str = "HS256"
    tempo_expiracao_token_minutos: int = 30

    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"

configuracoes = Configuracoes()
