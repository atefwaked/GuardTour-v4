from fastapi import APIRouter, Request, Form, HTTPException
from fastapi.responses import RedirectResponse
from fastapi.templating import Jinja2Templates

from core.auth import login_required
from database.connection import SessionLocal
from services.checkpoint_service import CheckpointService
from services.qr_service import QRService

router = APIRouter(
    prefix="/checkpoints",
    tags=["Checkpoints"],
)

templates = Jinja2Templates(directory="templates")


@router.get("")
def checkpoints(request: Request):

    auth = login_required(request)
    if auth:
        return auth

    db = SessionLocal()

    try:

        keyword = request.query_params.get("search", "").strip()

        if keyword:
            checkpoints = CheckpointService.search(db, keyword)
        else:
            checkpoints = CheckpointService.get_all(db)

        return templates.TemplateResponse(
            "checkpoints/index.html",
            {
                "request": request,
                "checkpoints": checkpoints,
                "search": keyword,
                "username": request.session["username"],
                "APP_NAME": "GuardTour Enterprise",
                "error": request.query_params.get("error"),
            },
        )

    finally:
        db.close()


@router.post("/create")
def create_checkpoint(
    checkpoint_code: str = Form(...),
    checkpoint_name: str = Form(...),
    location: str = Form(""),
):

    db = SessionLocal()

    try:

        checkpoint = CheckpointService.create(
            db,
            {
                "checkpoint_code": checkpoint_code,
                "checkpoint_name": checkpoint_name,
                "company_id": None,
                "location": location,
                "qr_code": "",
                "nfc_uid": "",
                "rfid_uid": "",
                "notes": "",
                "is_active": True,
            },
        )

        qr_file = QRService.generate(
            f"checkpoint_{checkpoint.id}",
            f"CHECKPOINT:{checkpoint.id}",
        )

        CheckpointService.update(
            db,
            checkpoint,
            {
                "qr_code": qr_file,
            },
        )

    finally:
        db.close()

    return RedirectResponse(
        "/checkpoints",
        status_code=303,
    )


@router.get("/{checkpoint_id}")
def checkpoint_details(
    checkpoint_id: int,
    request: Request,
):

    auth = login_required(request)
    if auth:
        return auth

    db = SessionLocal()

    try:

        checkpoint = CheckpointService.get(db, checkpoint_id)

        if not checkpoint:
            raise HTTPException(status_code=404)

        return templates.TemplateResponse(
            "checkpoints/details.html",
            {
                "request": request,
                "checkpoint": checkpoint,
                "username": request.session["username"],
                "APP_NAME": "GuardTour Enterprise",
            },
        )

    finally:
        db.close()


@router.get("/{checkpoint_id}/edit")
def edit_checkpoint_page(
    checkpoint_id: int,
    request: Request,
):

    auth = login_required(request)
    if auth:
        return auth

    db = SessionLocal()

    try:

        checkpoint = CheckpointService.get(db, checkpoint_id)

        if not checkpoint:
            raise HTTPException(status_code=404)

        return templates.TemplateResponse(
            "checkpoints/edit.html",
            {
                "request": request,
                "checkpoint": checkpoint,
                "username": request.session["username"],
            },
        )

    finally:
        db.close()


@router.post("/{checkpoint_id}/edit")
def edit_checkpoint(
    checkpoint_id: int,
    checkpoint_code: str = Form(...),
    checkpoint_name: str = Form(...),
    location: str = Form(""),
):

    db = SessionLocal()

    try:

        checkpoint = CheckpointService.get(db, checkpoint_id)

        if not checkpoint:
            raise HTTPException(status_code=404)

        CheckpointService.update(
            db,
            checkpoint,
            {
                "checkpoint_code": checkpoint_code,
                "checkpoint_name": checkpoint_name,
                "location": location,
            },
        )

    finally:
        db.close()

    return RedirectResponse(
        "/checkpoints",
        status_code=303,
    )


@router.post("/{checkpoint_id}/delete")
def delete_checkpoint(
    checkpoint_id: int,
    request: Request,
):

    auth = login_required(request)
    if auth:
        return auth

    db = SessionLocal()

    try:

        checkpoint = CheckpointService.get(
            db,
            checkpoint_id,
        )

        if not checkpoint:
            raise HTTPException(status_code=404)

        try:

            CheckpointService.delete(
                db,
                checkpoint,
            )

        except ValueError:

            return RedirectResponse(
                "/checkpoints?error=inuse",
                status_code=303,
            )

    finally:
        db.close()

    return RedirectResponse(
        "/checkpoints",
        status_code=303,
    )