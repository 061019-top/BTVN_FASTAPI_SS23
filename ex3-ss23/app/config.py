from typing import List

SECRET_KEY: str = "SUPER_SECRET_LEARNING_CENTER_KEY_2026"
ALGORITHM: str = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES: int = 30

ALLOWED_ORIGINS: List[str] = [
    "http://localhost:3000",
    "http://localhost:5173",
]
