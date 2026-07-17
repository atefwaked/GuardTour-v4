from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from starlette.middleware.sessions import SessionMiddleware

from config.settings import SECRET_KEY

from database.base import Base
from database.connection import engine
from routes.audit_logs import router as audit_logs_router

# Import all models so SQLAlchemy registers them
import models
# Routers
from routes import routers

@asynccontextmanager
async def lifespan(app: FastAPI):
    # Create missing tables only
    Base.metadata.create_all(bind=engine)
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