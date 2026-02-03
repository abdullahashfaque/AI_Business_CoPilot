from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    CHROMA_DB_DIR: str = "./chroma_db"
    EMBEDDING_MODEL: str = "all-MiniLM-L6-v2" # Free, fast, good quality model
    OPENAI_API_KEY: str = "" # Required for GPT-4o-mini
    
    class Config:
        env_file = ".env"
        extra = "ignore"

settings = Settings()
