from fastapi import FastAPI

from routes.health import router as health_router
from routes.items import router as items_router
from routes.users import router as users_router


app = FastAPI(
    title="PostgreSQL SQLModel Workshop API",
    description="Учебный проект FastAPI + PostgreSQL + SQLModel + Alembic.",
    version="1.0.0",
)

app.include_router(health_router)
app.include_router(users_router)
app.include_router(items_router)
