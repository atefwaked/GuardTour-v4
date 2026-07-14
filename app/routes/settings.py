from fastapi import APIRouter, Request
from fastapi.templating import Jinja2Templates

router = APIRouter()

templates = Jinja2Templates(directory="templates")


@router.get("/settings")
def settings(request: Request):

    return templates.TemplateResponse(
        "settings/index.html",
        {
            "request": request,
            "title": "Settings"
        }
    )