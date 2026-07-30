from fastapi import APIRouter, Request
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates

router = APIRouter(prefix="/admin", tags=["Administration"])

templates = Jinja2Templates(directory="app/templates")


@router.get("/", response_class=HTMLResponse)
async def administration_home(request: Request):
    return templates.TemplateResponse(
        "admin/index.html", {"request": request, "title": "Administration"}
    )
