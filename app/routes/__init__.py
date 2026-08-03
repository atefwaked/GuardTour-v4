from .about import router as about_router
from .alerts import router as alerts_router
from .auth import router as auth_router
from .checkpoints import router as checkpoints_router
from .companies import router as companies_router
from .dashboard import router as dashboard_router
from .device_api import router as device_api_router
from .devices import router as devices_router
from .guards import router as guards_router
from .live_api import router as live_api_router
from .patrol_live_api import router as patrol_live_api_router
from .live_tracking import router as live_tracking_router
from .mobile import router as mobile_router
from .patrol_runs import router as patrol_runs_router
from .patrol_templates import router as patrol_templates_router
from .reports import router as reports_router
from .settings import router as settings_router
from .users import router as users_router
from .patrol_replay_api import router as patrol_replay_api_router


routers = [
    auth_router,
    guards_router,
    companies_router,
    checkpoints_router,
    patrol_templates_router,
    patrol_runs_router,
    mobile_router,
    dashboard_router,
    devices_router,
    device_api_router,
    live_api_router,
    patrol_live_api_router,
    live_tracking_router,
    reports_router,
    settings_router,
    about_router,
    alerts_router,
    users_router,
    patrol_replay_api_router,
]
