from fastapi import APIRouter, Request, Depends, Form
from fastapi.responses import HTMLResponse, RedirectResponse
from fastapi.templating import Jinja2Templates
from sqlalchemy.orm import Session

from database.connection import get_db
from models.role import Role

router = APIRouter(prefix="/roles", tags=["Roles"])

templates = Jinja2Templates(directory="templates")


@router.get("/", response_class=HTMLResponse)
def roles_page(
    request: Request,
    db: Session = Depends(get_db),
):
    roles = (
        db.query(Role)
        .order_by(Role.id)
        .all()
    )

    return templates.TemplateResponse(
        "roles/index.html",
        {
            "request": request,
            "roles": roles,
        },
    )


@router.get("/{role_id}", response_class=HTMLResponse)
def role_details(
    role_id: int,
    request: Request,
    db: Session = Depends(get_db),
):
    role = (
        db.query(Role)
        .filter(Role.id == role_id)
        .first()
    )

    if not role:
        return HTMLResponse("Role not found", status_code=404)

    return templates.TemplateResponse(
        "roles/details.html",
        {
            "request": request,
            "role": role,
        },
    )


@router.post("/create")
def create_role(
    role_name: str = Form(...),
    description: str = Form(""),
    db: Session = Depends(get_db),
):
    exists = (
        db.query(Role)
        .filter(Role.role_name == role_name)
        .first()
    )

    if exists:
        return RedirectResponse("/roles/", status_code=303)

    role = Role(
        role_name=role_name,
        description=description,
    )

    db.add(role)
    db.commit()

    return RedirectResponse("/roles/", status_code=303)

@router.get("/{role_id}/edit", response_class=HTMLResponse)
def edit_role_page(
    role_id: int,
    request: Request,
    db: Session = Depends(get_db),
):
    role = (
        db.query(Role)
        .filter(Role.id == role_id)
        .first()
    )

    if not role:
        return HTMLResponse("Role not found", status_code=404)

    return templates.TemplateResponse(
        "roles/edit.html",
        {
            "request": request,
            "role": role,
        },
    )


@router.post("/{role_id}/edit")
def edit_role(
    role_id: int,
    role_name: str = Form(...),
    description: str = Form(""),
    db: Session = Depends(get_db),
):
    role = (
        db.query(Role)
        .filter(Role.id == role_id)
        .first()
    )

    if not role:
        return HTMLResponse("Role not found", status_code=404)

    exists = (
        db.query(Role)
        .filter(
            Role.role_name == role_name,
            Role.id != role_id
        )
        .first()
    )

    if exists:
        return RedirectResponse(
            f"/roles/{role_id}/edit",
            status_code=303,
        )

    role.role_name = role_name
    role.description = description

    db.commit()

    return RedirectResponse(
        "/roles/",
        status_code=303,
    )

@router.post("/{role_id}/delete")
def delete_role(
    role_id: int,
    db: Session = Depends(get_db),
):
    role = (
        db.query(Role)
        .filter(Role.id == role_id)
        .first()
    )

    if role:
        db.delete(role)
        db.commit()

    return RedirectResponse("/roles/", status_code=303)