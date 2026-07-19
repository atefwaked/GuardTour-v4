from fastapi import APIRouter, Request
from fastapi.templating import Jinja2Templates
from core.version import *

router = APIRouter()

templates = Jinja2Templates(directory="templates")


@router.get("/settings")
def settings(request: Request):

    return templates.TemplateResponse(
        "settings/index.html",
        {
            "request": request,
            "title": "TEST",
            "product_name": "TEST 123",
            # Product
            "product_name": PRODUCT_NAME,
            "version": VERSION,
            "build": BUILD,

            # License
            "license_status": "Active",
            "customer_name": "K.S.A ELTHOLATHIA",
            "license_key": "XXXX-XXXX-XXXX-XXXX",
        },
    )