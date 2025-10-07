from dotenv import load_dotenv
from pydantic import BaseModel
import os


class Settings(BaseModel):
    try:
        load_dotenv()
    except Exception as e:
        print(f"Error loading .env file: {e}")

    DATABASE_URL: str = os.getenv("DATABASE_URL")



settings = Settings()
