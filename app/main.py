from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from starlette.middleware.sessions import SessionMiddleware

from config.settings import SECRET_KEY

from database.base import Base
from database.connection import engine, SessionLocal
from database.seed_system_settings import seed_system_settings
from database.seed_permissions import seed_permissions
from routes.roles import router as roles_router
from routes.permissions import router as permissions_router
from routes.role_permissions import router as role_permissions_router
from websocket.routes import router as websocket_router
from routes import patrol_details
from routes.admin import router as admin_router

# تسجيل جميع الـ Models
import models

# جميع الـ Routers
from routes import routers
from routes.audit_logs import router as audit_logs_router


@asynccontextmanager
async def lifespan(app: FastAPI):
    # إنشاء الجداول غير الموجودة
    Base.metadata.create_all(bind=engine)

    # إدخال إعدادات النظام الافتراضية
    db = SessionLocal()
    try:
        seed_system_settings(db)
        seed_permissions(db)

    finally:
        db.close()

    yield


app = FastAPI(
    title="GuardTour Enterprise V4",
    lifespan=lifespan,
)

app.add_middleware(
    SessionMiddleware,
    secret_key=SECRET_KEY,
)

templates = Jinja2Templates(directory="templates")

app.mount("/static", StaticFiles(directory="static"), name="static")

# Register Routers
for router in routers:
    app.include_router(router)

app.include_router(audit_logs_router)
app.include_router(roles_router)
app.include_router(permissions_router)
app.include_router(role_permissions_router)
app.include_router(websocket_router)
app.include_router(patrol_details.router)
app.include_router(admin_router)
