from fastapi import APIRouter, Request, Depends
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
from sqlalchemy.orm import Session

from database.connection import get_db
from models.permission import Permission

router = APIRouter(prefix="/permissions", tags=["Permissions"])

templates = Jinja2Templates(directory="templates")


@router.get("/", response_class=HTMLResponse)
def permissions_page(
    request: Request,
    db: Session = Depends(get_db),
):
    permissions = (
        db.query(Permission)
        .order_by(Permission.permission_name)
        .all()
    )

    return templates.TemplateResponse(
        "permissions/index.html",
        {
            "request": request,
            "permissions": permissions,
        },
    )