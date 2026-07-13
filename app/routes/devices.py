from fastapi import APIRouter, Request, Form
from fastapi.responses import RedirectResponse
from fastapi.templating import Jinja2Templates


from core.auth import login_required
from database.connection import SessionLocal
from services.device_service import DeviceService
from services.guard_service import GuardService

router = APIRouter(
    prefix="/devices",
    tags=["Devices"],
)

templates = Jinja2Templates(directory="templates")


@router.get("")
def devices(request: Request):

    auth = login_required(request)
    if auth:
        return auth

    db = SessionLocal()

    try:

        devices = DeviceService.get_all(db)
        guards = GuardService.get_all(db)
        
        return templates.TemplateResponse(
            "devices/index.html",
            {
                "request": request,
                "devices": devices,
                "guards": guards,
                "username": request.session["username"],
                "APP_NAME": "GuardTour Enterprise",
            },
        )

    finally:
        db.close()


@router.post("/create")
def create_device(

    device_code: str = Form(...),
    imei: str = Form(...),
    android_id: str = Form(...),
    model: str = Form(...),
    battery: int = Form(100),

):

    db = SessionLocal()

    try:

        DeviceService.create(
            db,
            {
                "device_code": device_code,
                "imei": imei,
                "android_id": android_id,
                "model": model,
                "battery": battery,
                "is_online": False,
            },
        )

    finally:
        db.close()

    return RedirectResponse(
        url="/devices",
        status_code=303,
    )
@router.post("/assign")
def assign_device(

    device_id: int = Form(...),
    guard_id: int = Form(...),

):

    db = SessionLocal()

    try:

        device = DeviceService.get(
            db,
            device_id,
        )

        if device:

            DeviceService.update(
                db,
                device,
                {
                    "guard_id": guard_id,
                },
            )

    finally:
        db.close()

    return RedirectResponse(
        url="/devices",
        status_code=303,
    )