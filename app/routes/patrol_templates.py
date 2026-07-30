from fastapi import APIRouter, Request, Form, HTTPException
from fastapi.responses import RedirectResponse
from fastapi.templating import Jinja2Templates

from core.auth import login_required
from database.connection import SessionLocal

from services.patrol_template_service import PatrolTemplateService
from services.patrol_template_detail_service import PatrolTemplateDetailService
from services.checkpoint_service import CheckpointService

router = APIRouter(
    prefix="/patrol-templates",
    tags=["Patrol Templates"],
)

templates = Jinja2Templates(directory="templates")


@router.get("")
def patrol_templates(request: Request):

    auth = login_required(request)
    if auth:
        return auth

    db = SessionLocal()

    try:

        patrols = PatrolTemplateService.get_all(db)

        return templates.TemplateResponse(
            "patrol_templates/index.html",
            {
                "request": request,
                "patrols": patrols,
                "username": request.session["username"],
                "APP_NAME": "GuardTour Enterprise",
            },
        )

    finally:
        db.close()


@router.post("/create")
def create_patrol(
    patrol_code: str = Form(...),
    patrol_name: str = Form(...),
    expected_minutes: int = Form(...),
):

    db = SessionLocal()

    try:

        PatrolTemplateService.create(
            db,
            {
                "patrol_code": patrol_code,
                "patrol_name": patrol_name,
                "company_id": None,
                "description": "",
                "expected_minutes": expected_minutes,
                "is_active": True,
            },
        )

    finally:
        db.close()

    return RedirectResponse(
        url="/patrol-templates",
        status_code=303,
    )


@router.get("/{patrol_id}")
def patrol_details(
    patrol_id: int,
    request: Request,
):

    auth = login_required(request)
    if auth:
        return auth

    db = SessionLocal()

    try:

        patrol = PatrolTemplateService.get(db, patrol_id)

        if not patrol:
            raise HTTPException(status_code=404)

        details = PatrolTemplateDetailService.get_by_patrol(
            db,
            patrol_id,
        )

        checkpoints = CheckpointService.get_all(db)

        return templates.TemplateResponse(
            "patrol_templates/details.html",
            {
                "request": request,
                "patrol": patrol,
                "details": details,
                "checkpoints": checkpoints,
                "username": request.session["username"],
                "APP_NAME": "GuardTour Enterprise",
            },
        )

    finally:
        db.close()


@router.get("/{patrol_id}/edit")
def edit_patrol(
    patrol_id: int,
    request: Request,
):

    auth = login_required(request)
    if auth:
        return auth

    db = SessionLocal()

    try:

        patrol = PatrolTemplateService.get(db, patrol_id)

        if not patrol:
            raise HTTPException(status_code=404)

        return templates.TemplateResponse(
            "patrol_templates/edit.html",
            {
                "request": request,
                "patrol": patrol,
                "username": request.session["username"],
                "APP_NAME": "GuardTour Enterprise",
            },
        )

    finally:
        db.close()


@router.post("/{patrol_id}/edit")
def save_patrol(
    patrol_id: int,
    patrol_code: str = Form(...),
    patrol_name: str = Form(...),
    expected_minutes: int = Form(...),
    description: str = Form(""),
    is_active: bool = Form(False),
):

    db = SessionLocal()

    try:

        PatrolTemplateService.update(
            db,
            patrol_id,
            {
                "patrol_code": patrol_code,
                "patrol_name": patrol_name,
                "description": description,
                "expected_minutes": expected_minutes,
                "is_active": is_active,
            },
        )

    finally:
        db.close()

    return RedirectResponse(
        url="/patrol-templates",
        status_code=303,
    )


@router.post("/{patrol_id}/add-checkpoint")
def add_checkpoint(
    patrol_id: int,
    checkpoint_id: int = Form(...),
):

    db = SessionLocal()

    try:

        PatrolTemplateDetailService.create(
            db,
            {
                "patrol_template_id": patrol_id,
                "checkpoint_id": checkpoint_id,
                "expected_minutes": 5,
            },
        )

    finally:
        db.close()

    return RedirectResponse(
        url=f"/patrol-templates/{patrol_id}",
        status_code=303,
    )


@router.post("/details/{detail_id}/move-up")
def move_up(detail_id: int):

    db = SessionLocal()

    try:

        item = PatrolTemplateDetailService.get(db, detail_id)

        if not item:
            raise HTTPException(status_code=404)

        patrol_id = item.patrol_template_id

        PatrolTemplateDetailService.move_up(
            db,
            detail_id,
        )

    finally:
        db.close()

    return RedirectResponse(
        url=f"/patrol-templates/{patrol_id}",
        status_code=303,
    )


@router.post("/details/{detail_id}/move-down")
def move_down(detail_id: int):

    db = SessionLocal()

    try:

        item = PatrolTemplateDetailService.get(db, detail_id)

        if not item:
            raise HTTPException(status_code=404)

        patrol_id = item.patrol_template_id

        PatrolTemplateDetailService.move_down(
            db,
            detail_id,
        )

    finally:
        db.close()

    return RedirectResponse(
        url=f"/patrol-templates/{patrol_id}",
        status_code=303,
    )


@router.post("/details/{detail_id}/delete")
def delete_checkpoint(
    detail_id: int,
):

    db = SessionLocal()

    try:

        item = PatrolTemplateDetailService.get(
            db,
            detail_id,
        )

        if not item:
            raise HTTPException(status_code=404)

        patrol_id = item.patrol_template_id

        PatrolTemplateDetailService.delete(
            db,
            item,
        )

    finally:
        db.close()

    return RedirectResponse(
        url=f"/patrol-templates/{patrol_id}",
        status_code=303,
    )


@router.post("/{patrol_id}/delete")
def delete_patrol(
    patrol_id: int,
):

    db = SessionLocal()

    try:
        PatrolTemplateService.delete(
            db,
            patrol_id,
        )

    finally:
        db.close()

    return RedirectResponse(
        url="/patrol-templates",
        status_code=303,
    )
