from fastapi import APIRouter, Request
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates

router = APIRouter(tags=["Live Tracking"])

templates = Jinja2Templates(directory="templates")


@router.get("/live-tracking", response_class=HTMLResponse)
def live_tracking(request: Request):

    return templates.TemplateResponse(
        "live_tracking/index.html",
        {
            "request": request,
        },
    )
