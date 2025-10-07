import os
from pydantic import BaseSettings

class Settings(BaseSettings):
    db_url: str = "sqlite+aiosqlite:///./contracts.db"
    contract_storage_path: str = "./contracts_storage"
    fernet_key: str = os.environ.get("FERNET_KEY", "")

def get_settings():
    return Settings()
