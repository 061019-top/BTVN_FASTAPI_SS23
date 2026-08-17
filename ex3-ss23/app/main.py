from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.config import ALLOWED_ORIGINS
from app.middleware import RequestLoggingMiddleware
from app.routers.auth import router as auth_router
from app.routers.health import router as health_router
from app.routers.resource import router as resource_router
from app.routers.user import router as user_router

app = FastAPI(title="Learning Resource Management API", version="1.0.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=ALLOWED_ORIGINS,
    allow_credentials=True,
    allow_methods=["GET", "POST", "PATCH", "DELETE", "OPTIONS"],
    allow_headers=["Authorization", "Content-Type"],
)

app.add_middleware(RequestLoggingMiddleware)

app.include_router(health_router)
app.include_router(auth_router)
app.include_router(user_router)
app.include_router(resource_router)
