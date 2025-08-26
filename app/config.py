#Centralizar toda a configuração

from pydantic_settings import BaseSetting, SettingsConfigDict

class Settings(BaseSetting):
    MONGODB_URI: str
    DB_NAME: str = "aula_nosql"

    #Configurar o pydantic para ler o arquivo .env
    model_config = SettingsConfigDict(
        env_file=".env",
        env_prefix="",
        extra="ignore"
    )

settings = Settings