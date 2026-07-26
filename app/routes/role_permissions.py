from fastapi import APIRouter, Request, Depends, Form
from fastapi.responses import HTMLResponse, RedirectResponse
from fastapi.templating import Jinja2Templates
from sqlalchemy.orm import Session

from database.connection import get_db
from models.role import Role
from models.permission import Permission
from models.role_permission import RolePermission

router = APIRouter(tags=["Role Permissions"])

templates = Jinja2Templates(directory="templates")


@router.get("/roles/{role_id}/permissions", response_class=HTMLResponse)
def role_permissions_page(
    role_id: int,
    request: Request,
    db: Session = Depends(get_db),
):
    role = db.query(Role).filter(Role.id == role_id).first()

    if not role:
        return HTMLResponse("Role not found", status_code=404)

    permissions = (
        db.query(Permission)
        .order_by(Permission.permission_name)
        .all()
    )

    assigned = {
        rp.permission_id
        for rp in db.query(RolePermission)
        .filter(RolePermission.role_id == role_id)
        .all()
    }

    return templates.TemplateResponse(
        "roles/permissions.html",
        {
            "request": request,
            "role": role,
            "permissions": permissions,
            "assigned": assigned,
        },
    )
@router.post("/roles/{role_id}/permissions")
def save_role_permissions(
    role_id: int,
    permission_ids: list[int] = Form(default=[]),
    db: Session = Depends(get_db),
):
    role = db.query(Role).filter(Role.id == role_id).first()

    if not role:
        return HTMLResponse("Role not found", status_code=404)

    # حذف الصلاحيات القديمة
    db.query(RolePermission).filter(
        RolePermission.role_id == role_id
    ).delete()

    # إضافة الصلاحيات الجديدة
    for permission_id in permission_ids:
        db.add(
            RolePermission(
                role_id=role_id,
                permission_id=permission_id,
            )
        )

    db.commit()

    return RedirectResponse(
        f"/roles/{role_id}/permissions",
        status_code=303,
    )