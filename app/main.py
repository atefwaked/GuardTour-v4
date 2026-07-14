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
from models.device import Device
from routes.devices import router as devices_router
from routes.live_api import router as live_api_router

from models.guard import Guard
from models.company import Company
from models.checkpoint import Checkpoint
from routes.checkpoints import router as checkpoints_router
from models.patrol_template import PatrolTemplate
from models.patrol_template_detail import PatrolTemplateDetail
from models.patrol_run import PatrolRun
from models.patrol_log import PatrolLog
from routes.mobile import router as mobile_router
from routes.dashboard import router as dashboard_router
from routes.device_api import router as device_api_router
from routes.reports import router as reports_router
from routes.settings import router as settings_router
from routes.about import router as about_router
from routes.live_tracking import router as live_tracking_router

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
app.include_router(mobile_router)
app.include_router(dashboard_router)
app.include_router(devices_router)
app.include_router(device_api_router)
app.include_router(live_api_router)
app.include_router(live_tracking_router)
app.include_router(reports_router)
app.include_router(settings_router)
app.include_router(about_router)
