from fastapi import APIRouter, Request
from fastapi.templating import Jinja2Templates
import platform

from core.version import *

from database.connection import SessionLocal
from models.guard import Guard
from models.device import Device
from models.checkpoint import Checkpoint
from models.patrol_run import PatrolRun

router = APIRouter()

templates = Jinja2Templates(directory="templates")


@router.get("/about")
def about(request: Request):

    db = SessionLocal()

    try:
       

        return templates.TemplateResponse(
            "about/index.html",
            {
                "request": request,
                "title": f"About {PRODUCT_NAME}",

                "product_name": PRODUCT_NAME,
                "version": VERSION,
                "build": BUILD,
                "author": AUTHOR,
                "company": COMPANY,
                "copyright": COPYRIGHT,

                "python_version": platform.python_version(),

                "guard_count": db.query(Guard).count(),

                "device_count": db.query(Device).count(),

                "checkpoint_count": db.query(Checkpoint).count(),

                "running_patrols": (
                    db.query(PatrolRun)
                    .filter(PatrolRun.status == "Running")
                    .count()
                ),
            },
        )

    finally:
        db.close()