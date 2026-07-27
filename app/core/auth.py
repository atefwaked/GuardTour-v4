from fastapi import Request, HTTPException
from fastapi.responses import RedirectResponse

from database.connection import SessionLocal
from models.user import User


def get_current_user(request: Request) -> User:

    user_id = request.session.get("user_id")

    if not user_id:
        raise HTTPException(status_code=401, detail="Login required")

    db = SessionLocal()

    try:
        user = (
            db.query(User)
            .filter(User.id == user_id)
            .first()
        )

        if not user or not user.is_active:
            raise HTTPException(status_code=401, detail="Invalid session")

        return user

    finally:
        db.close()


def login_required(request: Request):

    if "user_id" not in request.session:
        return RedirectResponse(
            "/login",
            status_code=302,
        )

    return None


def require_role(request: Request, roles: list[str]):

    role = request.session.get("role")

    if not role:
        raise HTTPException(
            status_code=401,
            detail="Login required",
        )

    # Super Admin has full access
    if role.lower() == "super_admin":
        return

    if role.lower() not in [r.lower() for r in roles]:
        raise HTTPException(
            status_code=403,
            detail="Access denied",
        )