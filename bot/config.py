import os
from typing import Optional
from dotenv import load_dotenv

load_dotenv()

class Config:
    MANIFOLD_API_KEY: str = os.getenv("MANIFOLD_API_KEY", "")
    BOT_USERNAME: str = os.getenv("BOT_USERNAME", "")
    OPENAI_API_KEY: Optional[str] = os.getenv("OPENAI_API_KEY")

    @classmethod
    def validate(cls) -> None:
        if not cls.MANIFOLD_API_KEY:
            raise ValueError("MANIFOLD_API_KEY is required")
        if not cls.BOT_USERNAME:
            raise ValueError("BOT_USERNAME is required")