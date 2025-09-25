from pydantic import BaseSettings

class Settings(BaseSettings):
    API_KEY: str
    SECRET_KEY: str
    USER_NAME: str
    PASSWORD: str

    class Config:
        env_file = ".env"

settings = Settings()