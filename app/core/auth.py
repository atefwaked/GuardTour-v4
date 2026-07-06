from fastapi import Request
from fastapi.responses import RedirectResponse


def login_required(request: Request):

    if "user_id" not in request.session:
        return RedirectResponse("/login")

    return None