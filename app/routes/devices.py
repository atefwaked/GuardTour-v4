from fastapi import APIRouter, Request, Form, HTTPException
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

        keyword = request.query_params.get("search", "").strip()

        if keyword:
            devices = DeviceService.search(db, keyword)
        else:
            devices = DeviceService.get_all(db)

        guards = GuardService.get_all(db)

        return templates.TemplateResponse(
            "devices/index.html",
            {
                "request": request,
                "devices": devices,
                "guards": guards,
                "search": keyword,
                "username": request.session["username"],
                "APP_NAME": "GuardTour Enterprise",
            },
        )

    finally:
        db.close()


@router.post("/create")
def create_device(
    request: Request,
    device_code: str = Form(...),
    imei: str = Form(...),
    android_id: str = Form(...),
    model: str = Form(...),
    battery: int = Form(100),
):

    auth = login_required(request)
    if auth:
        return auth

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

        return RedirectResponse(
            "/devices",
            status_code=303,
        )

    finally:
        db.close()


@router.get("/{device_id}/edit")
def edit_device_page(
    request: Request,
    device_id: int,
):

    auth = login_required(request)
    if auth:
        return auth

    db = SessionLocal()

    try:

        device = DeviceService.get(db, device_id)

        if not device:
            raise HTTPException(status_code=404)

        guards = GuardService.get_all(db)

        return templates.TemplateResponse(
            "devices/edit.html",
            {
                "request": request,
                "device": device,
                "guards": guards,
                "username": request.session["username"],
            },
        )

    finally:
        db.close()


@router.post("/{device_id}/edit")
def edit_device(
    request: Request,
    device_id: int,
    device_code: str = Form(...),
    imei: str = Form(...),
    android_id: str = Form(...),
    model: str = Form(...),
    battery: int = Form(...),
    guard_id: int | None = Form(None),
):

    auth = login_required(request)
    if auth:
        return auth

    db = SessionLocal()

    try:

        device = DeviceService.get(db, device_id)

        if not device:
            raise HTTPException(status_code=404)

        DeviceService.update(
            db,
            device,
            {
                "device_code": device_code,
                "imei": imei,
                "android_id": android_id,
                "model": model,
                "battery": battery,
                "guard_id": guard_id,
            },
        )
        
        return RedirectResponse(
            "/devices",
            status_code=303,
        )

    finally:
        db.close()


@router.post("/assign")
def assign_device(
    request: Request,
    device_id: int = Form(...),
    guard_id: int = Form(...),
):

    auth = login_required(request)
    if auth:
        return auth

    db = SessionLocal()

    try:

        device = DeviceService.get(
            db,
            device_id,
        )

        if not device:
            raise HTTPException(status_code=404)

        DeviceService.update(
            db,
            device,
            {
                "guard_id": guard_id,
            },
        )

        return RedirectResponse(
            "/devices",
            status_code=303,
        )

    finally:
        db.close()


@router.post("/{device_id}/delete")
def delete_device(
    request: Request,
    device_id: int,
):

    auth = login_required(request)
    if auth:
        return auth

    db = SessionLocal()

    try:

        device = DeviceService.get(
            db,
            device_id,
        )

        if not device:
            raise HTTPException(status_code=404)

        deleted = DeviceService.delete(
            db,
            device,
        )

        if not deleted:

            return RedirectResponse(
                "/devices?error=assigned",
                status_code=303,
            )

        return RedirectResponse(
            "/devices",
            status_code=303,
        )

    finally:
        db.close() 