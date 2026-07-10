from fastapi import FastAPI, Request
from fastapi.responses import RedirectResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from starlette.middleware.sessions import SessionMiddleware
from routes.guards import router as guards_router
from routes.auth import router as auth_router
from core.auth import login_required
from config.settings import SECRET_KEY
from routes.companies import router as companies_router
from database.base import Base
from database.connection import engine

from models.guard import Guard
from models.company import Company
from models.checkpoint import Checkpoint
from routes.checkpoints import router as checkpoints_router
from models.patrol_template import PatrolTemplate
from models.patrol_template_detail import PatrolTemplateDetail
from models.patrol_run import PatrolRun
from models.patrol_log import PatrolLog

from routes.patrol_templates import router as patrol_templates_router
from routes.patrol_runs import router as patrol_runs_router
app = FastAPI(title="GuardTour Enterprise V4")
Base.metadata.create_all(bind=engine)
app.add_middleware(
    SessionMiddleware,
    secret_key=SECRET_KEY,
)

templates = Jinja2Templates(directory="templates")

app.mount("/static", StaticFiles(directory="static"), name="static")

app.include_router(auth_router)
app.include_router(guards_router)
app.include_router(companies_router)
app.include_router(checkpoints_router)
app.include_router(patrol_templates_router)
app.include_router(patrol_runs_router)


@app.get("/")
async def dashboard(request: Request):

    auth = login_required(request)

    if auth:
        return auth

    return templates.TemplateResponse(
        "dashboard/index.html",
        {
            "request": request,
            "APP_NAME": "GuardTour Enterprise",
            "APP_VERSION": "4.0.0-dev",
            "username": request.session["username"],
        },
    )