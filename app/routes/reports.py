from fastapi import APIRouter, Request
from fastapi.responses import StreamingResponse
from fastapi.templating import Jinja2Templates

from database.connection import SessionLocal
from services.report_service import ReportService

router = APIRouter()

templates = Jinja2Templates(directory="templates")


@router.get("/reports")
def reports(request: Request):

    db = SessionLocal()

    try:

        search = request.query_params.get(
            "search",
            "",
        ).strip()

        status = request.query_params.get(
            "status",
            "",
        ).strip()

        date_from = request.query_params.get(
            "date_from",
            "",
        ).strip()

        date_to = request.query_params.get(
            "date_to",
            "",
        ).strip()

        page = int(
            request.query_params.get(
                "page",
                1,
            )
        )

        data = ReportService.get_reports(
            db=db,
            search=search,
            status=status,
            date_from=date_from,
            date_to=date_to,
            page=page,
        )

        return templates.TemplateResponse(
            "reports/index.html",
            {
                "request": request,
                "title": "Reports",
                "search": search,
                "status": status,
                "date_from": date_from,
                "date_to": date_to,
                **data,
            },
        )

    finally:
        db.close()


@router.get("/reports/export/excel")
def export_excel(request: Request):
    db = SessionLocal()

    try:

        output = ReportService.export_excel(
            db=db,
            search=request.query_params.get("search", "").strip(),
            status=request.query_params.get("status", "").strip(),
            date_from=request.query_params.get("date_from", "").strip(),
            date_to=request.query_params.get("date_to", "").strip(),
        )
        return StreamingResponse(
            output,
            media_type="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
            headers={"Content-Disposition": "attachment; filename=PatrolReports.xlsx"},
        )

    finally:
        db.close()


@router.get("/reports/export/pdf")
def export_pdf(request: Request):

    db = SessionLocal()

    try:

        output = ReportService.export_pdf(
            db=db,
            search=request.query_params.get("search", "").strip(),
            status=request.query_params.get("status", "").strip(),
            date_from=request.query_params.get("date_from", "").strip(),
            date_to=request.query_params.get("date_to", "").strip(),
        )
        return StreamingResponse(
            output,
            media_type="application/pdf",
            headers={"Content-Disposition": "attachment; filename=PatrolReport.pdf"},
        )

    finally:
        db.close()
