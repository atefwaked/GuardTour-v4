from fastapi import APIRouter, Request
from fastapi.templating import Jinja2Templates

from core.auth import login_required
from database.connection import SessionLocal
from services.audit_log_service import AuditLogService

router = APIRouter(
    prefix="/audit-logs",
    tags=["Audit Logs"],
)

templates = Jinja2Templates(directory="templates")


@router.get("")
def audit_logs(request: Request):

    auth = login_required(request)
    if auth:
        return auth

    db = SessionLocal()

    try:

        username = request.query_params.get("username", "")
        module = request.query_params.get("module", "")
        action = request.query_params.get("action", "")

        if username or module or action:
            logs = AuditLogService.search(
                db,
                username=username,
                module=module,
                action=action,
            )
        else:
            logs = AuditLogService.get_all(db)

        return templates.TemplateResponse(
            "audit_logs/index.html",
            {
                "request": request,
                "logs": logs,
                "username": request.session["username"],
            },
        )

    finally:
        db.close()
