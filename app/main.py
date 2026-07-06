from fastapi import FastAPI, Request
from fastapi.responses import RedirectResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from starlette.middleware.sessions import SessionMiddleware
from routes.guards import router as guards_router
from routes.auth import router as auth_router
from core.auth import login_required
from config.settings import SECRET_KEY

app = FastAPI(title="GuardTour Enterprise V4")

app.add_middleware(
    SessionMiddleware,
    secret_key=SECRET_KEY,
)

templates = Jinja2Templates(directory="templates")

app.mount("/static", StaticFiles(directory="static"), name="static")

app.include_router(auth_router)
app.include_router(guards_router)

@app.get("/")
async def dashboard(request: Request):

    auth = login_required(request)

    if auth:
        return auth

    return templates.TemplateResponse(
        "dashboard/index.html",
        {
            "request": request,
            "APP_NAME": "GuardTour Enterprise",
            "APP_VERSION": "4.0.0-dev",
            "username": request.session["username"],
        },
    )