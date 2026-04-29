import os
from dotenv import load_dotenv

load_dotenv()

class Settings:
    app_name: str = os.getenv("APP_NAME", "Monitorix AI")
    env: str = os.getenv("ENV", "development")

settings = Settings()