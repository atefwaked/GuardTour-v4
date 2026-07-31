from fastapi import APIRouter, Request, Form, Depends, HTTPException, UploadFile, File
from fastapi.responses import RedirectResponse
from fastapi.templating import Jinja2Templates
from sqlalchemy.orm import Session
import os
import uuid

from core.auth import login_required
from database.connection import SessionLocal, get_db
from services.guard_service import GuardService

router = APIRouter(
    prefix="/guards",
    tags=["Guards"],
)

templates = Jinja2Templates(directory="templates")


@router.get("")
def guards(request: Request):

    auth = login_required(request)
    if auth:
        return auth

    db = SessionLocal()

    try:

        keyword = request.query_params.get("search", "").strip()

        if keyword:
            guards = GuardService.search(db, keyword)
        else:
            guards = GuardService.get_all(db)

        return templates.TemplateResponse(
            "guards/index.html",
            {
                "request": request,
                "guards": guards,
                "search": keyword,
                "username": request.session["username"],
                "APP_NAME": "GuardTour Enterprise",
            },
        )

    finally:
        db.close()


@router.post("/create")
def create_guard(
    request: Request,
    guard_code: str = Form(...),
    full_name: str = Form(...),
    mobile: str = Form(""),
    company: str = Form(""),
):

    auth = login_required(request)
    if auth:
        return auth

    db = SessionLocal()

    try:

        GuardService.create(
            db,
            {
                "guard_code": guard_code,
                "full_name": full_name,
                "mobile": mobile,
                "company": company,
                "branch": "",
                "department": "",
                "shift": "",
                "job_title": "",
                "email": "",
                "national_id": "",
                "photo": "",
                "qr_code": "",
                "nfc_uid": "",
                "rfid_uid": "",
                "notes": "",
                "is_active": True,
            },
        )

        return RedirectResponse(
            "/guards",
            status_code=303,
        )

    finally:
        db.close()


@router.get("/{guard_id}")
def guard_details(
    guard_id: int,
    request: Request,
    db: Session = Depends(get_db),
):

    auth = login_required(request)
    if auth:
        return auth

    guard = GuardService.get(db, guard_id)

    if not guard:
        raise HTTPException(status_code=404)

    return templates.TemplateResponse(
        "guards/details.html",
        {
            "request": request,
            "guard": guard,
            "username": request.session["username"],
        },
    )


@router.get("/{guard_id}/edit")
def edit_guard_page(
    guard_id: int,
    request: Request,
):

    auth = login_required(request)
    if auth:
        return auth

    db = SessionLocal()

    try:

        guard = GuardService.get(db, guard_id)

        if not guard:
            raise HTTPException(status_code=404)

        return templates.TemplateResponse(
            "guards/edit.html",
            {
                "request": request,
                "guard": guard,
                "username": request.session["username"],
            },
        )

    finally:
        db.close()


@router.post("/{guard_id}/edit")
def edit_guard(
    request: Request,
    guard_id: int,
    guard_code: str = Form(...),
    full_name: str = Form(...),
    mobile: str = Form(""),
    company: str = Form(""),
    photo: UploadFile | None = File(None),
):

    auth = login_required(request)
    if auth:
        return auth

    db = SessionLocal()

    try:

        guard = GuardService.get(db, guard_id)

        if not guard:
            raise HTTPException(status_code=404)

        photo_name = guard.photo

        if photo and photo.filename:

            os.makedirs("static/uploads/guards", exist_ok=True)

            ext = photo.filename.rsplit(".", 1)[-1]
            photo_name = f"{uuid.uuid4()}.{ext}"

            with open(
                f"static/uploads/guards/{photo_name}",
                "wb",
            ) as buffer:

                buffer.write(photo.file.read())

        GuardService.update(
            db,
            guard,
            {
                "guard_code": guard_code,
                "full_name": full_name,
                "mobile": mobile,
                "company": company,
                "photo": photo_name,
            },
        )

        return RedirectResponse(
            "/guards",
            status_code=303,
        )

    finally:
        db.close()

@router.post("/{guard_id}/delete")
def delete_guard(
    request: Request,
    guard_id: int,
):

    auth = login_required(request)

    if auth:
        return auth

    db = SessionLocal()

    try:

        guard = GuardService.get(db, guard_id)

        if not guard:
            raise HTTPException(status_code=404)

        success, message = GuardService.delete(db, guard)

        if not success:

            return RedirectResponse(
                f"/guards?error={message}",
                status_code=303,
            )

        return RedirectResponse(
            f"/guards?success={message}",
            status_code=303,
        )

    finally:
        db.close()