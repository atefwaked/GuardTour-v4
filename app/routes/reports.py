from io import BytesIO

from fastapi import APIRouter, Request
from fastapi.responses import StreamingResponse
from fastapi.templating import Jinja2Templates

from openpyxl import Workbook

from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas

from sqlalchemy import Date, cast, func, or_

from database.connection import SessionLocal

from models.guard import Guard
from models.patrol_run import PatrolRun
from models.patrol_template import PatrolTemplate

from openpyxl import Workbook

from sqlalchemy import Date
from sqlalchemy import cast
from sqlalchemy import func
from sqlalchemy import or_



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

        query = db.query(PatrolRun)

        if search:

            query = (
                query.join(Guard)
                .join(PatrolTemplate)
                .filter(
                    or_(
                        Guard.full_name.ilike(f"%{search}%"),
                        PatrolTemplate.patrol_name.ilike(f"%{search}%"),
                    )
                )
            )

        patrols = (
            query.order_by(PatrolRun.id.desc())
            .all()
        )

        total_patrols = (
            db.query(PatrolRun)
            .count()
        )

        running_patrols = (
            db.query(PatrolRun)
            .filter(
                PatrolRun.status == "Running"
            )
            .count()
        )

        completed_patrols = (
            db.query(PatrolRun)
            .filter(
                PatrolRun.status == "Completed"
            )
            .count()
        )

        daily_patrols = (
            db.query(
                cast(
                    PatrolRun.completed_at,
                    Date,
                ).label("day"),
                func.count(
                    PatrolRun.id
                ).label("count"),
            )
            .filter(
                PatrolRun.completed_at.isnot(None)
            )
            .group_by(
                cast(
                    PatrolRun.completed_at,
                    Date,
                )
            )
            .order_by(
                cast(
                    PatrolRun.completed_at,
                    Date,
                )
            )
            .all()
        )

        chart_labels = [
            str(row.day)
            for row in daily_patrols
        ]

        chart_values = [
            row.count
            for row in daily_patrols
        ]

        return templates.TemplateResponse(
            "reports/index.html",
            {
                "request": request,
                "title": "Reports",
                "patrols": patrols,
                "search": search,
                "total_patrols": total_patrols,
                "running_patrols": running_patrols,
                "completed_patrols": completed_patrols,
                "chart_labels": chart_labels,
                "chart_values": chart_values,
            },
        )

    finally:

        db.close()


@router.get("/reports/export/excel")
def export_excel():

    db = SessionLocal()

    try:

        workbook = Workbook()

        sheet = workbook.active

        sheet.title = "Patrol Reports"

        sheet.append(
            [
                "ID",
                "Patrol",
                "Guard",
                "Status",
                "Started",
                "Completed",
            ]
        )

        patrols = (
            db.query(PatrolRun)
            .order_by(PatrolRun.id.desc())
            .all()
        )

        for run in patrols:

            sheet.append(
                [
                    run.id,
                    run.patrol.patrol_name,
                    run.guard.full_name,
                    run.status,
                    str(run.started_at or ""),
                    str(run.completed_at or ""),
                ]
            )

        output = BytesIO()

        workbook.save(output)

        output.seek(0)

        return StreamingResponse(
            output,
            media_type="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
            headers={
                "Content-Disposition":
                "attachment; filename=PatrolReports.xlsx"
            },
        )

    finally:

        db.close()
from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas
from fastapi.responses import StreamingResponse
from io import BytesIO


@router.get("/reports/export/pdf")
def export_pdf():

    db = SessionLocal()

    try:

        patrols = (
            db.query(PatrolRun)
            .order_by(PatrolRun.id.desc())
            .all()
        )

        buffer = BytesIO()

        pdf = canvas.Canvas(buffer, pagesize=A4)

        pdf.setFont("Helvetica-Bold", 16)
        pdf.drawString(40, 810, "GuardTour Patrol Report")

        y = 780

        pdf.setFont("Helvetica", 10)

        for run in patrols:

            pdf.drawString(
                40,
                y,
                f"#{run.id} | {run.patrol.patrol_name} | "
                f"{run.guard.full_name} | {run.status}"
            )

            y -= 20

            if y < 40:
                pdf.showPage()
                pdf.setFont("Helvetica", 10)
                y = 800

        pdf.save()

        buffer.seek(0)

        return StreamingResponse(
            buffer,
            media_type="application/pdf",
            headers={
                "Content-Disposition":
                "attachment; filename=PatrolReport.pdf"
            },
        )

    finally:

        db.close()