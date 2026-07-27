from fastapi import APIRouter, Request
from fastapi.templating import Jinja2Templates

router = APIRouter()

templates = Jinja2Templates(directory="templates")


@router.get("/patrols/{patrol_id}")
async def patrol_details(
    request: Request,
    patrol_id: int
):
    return templates.TemplateResponse(
        "patrols/details.html",
        {
            "request": request,
            "patrol_id": patrol_id
        }
    )