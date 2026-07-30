from io import BytesIO

from openpyxl import Workbook
from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas
from sqlalchemy import Date, cast, func, or_

from models.guard import Guard
from models.patrol_run import PatrolRun
from models.patrol_template import PatrolTemplate
from datetime import timedelta


class ReportService:

    @staticmethod
    def get_reports(
        db,
        search="",
        status="",
        date_from="",
        date_to="",
        page=1,
        page_size=20,
    ):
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

        if status:
            query = query.filter(PatrolRun.status == status)

        if date_from:
            query = query.filter(cast(PatrolRun.started_at, Date) >= date_from)

        if date_to:
            query = query.filter(cast(PatrolRun.started_at, Date) <= date_to)
        total_records = query.count()

        offset = (page - 1) * page_size

        patrols = (
            query.order_by(PatrolRun.id.desc()).offset(offset).limit(page_size).all()
        )
        for run in patrols:

            if run.started_at and run.completed_at:
                run.duration_text = ReportService.format_duration(
                    run.completed_at - run.started_at
                )
            else:
                run.duration_text = "-"

        total_patrols = db.query(PatrolRun).count()

        running_patrols = (
            db.query(PatrolRun).filter(PatrolRun.status == "Running").count()
        )

        completed_patrols = (
            db.query(PatrolRun).filter(PatrolRun.status == "Completed").count()
        )

        daily_patrols = (
            db.query(
                cast(
                    PatrolRun.completed_at,
                    Date,
                ).label("day"),
                func.count(PatrolRun.id).label("count"),
            )
            .filter(PatrolRun.completed_at.isnot(None))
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

        return {
            "patrols": patrols,
            "total_patrols": total_patrols,
            "running_patrols": running_patrols,
            "completed_patrols": completed_patrols,
            "chart_labels": [str(r.day) for r in daily_patrols],
            "chart_values": [r.count for r in daily_patrols],
            "page": page,
            "page_size": page_size,
            "total_records": total_records,
            "total_pages": (total_records + page_size - 1) // page_size,
            "pages": list(range(1, ((total_records + page_size - 1) // page_size) + 1)),
        }

    @staticmethod
    def export_excel(
        db,
        search="",
        status="",
        date_from="",
        date_to="",
    ):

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

        patrols = db.query(PatrolRun).order_by(PatrolRun.id.desc()).all()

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

        return output

    @staticmethod
    def export_pdf(
        db,
        search="",
        status="",
        date_from="",
        date_to="",
    ):

        patrols = db.query(PatrolRun).order_by(PatrolRun.id.desc()).all()

        buffer = BytesIO()

        pdf = canvas.Canvas(
            buffer,
            pagesize=A4,
        )

        pdf.setFont("Helvetica-Bold", 16)
        pdf.drawString(40, 810, "GuardTour Patrol Report")

        y = 780

        pdf.setFont("Helvetica", 10)

        for run in patrols:

            pdf.drawString(
                40,
                y,
                f"#{run.id} | "
                f"{run.patrol.patrol_name} | "
                f"{run.guard.full_name} | "
                f"{run.status}",
            )

            y -= 20

            if y < 40:
                pdf.showPage()
                pdf.setFont("Helvetica", 10)
                y = 800

        pdf.save()

        buffer.seek(0)

        return buffer

    @staticmethod
    def format_duration(duration):

        if not duration:
            return "-"

        total = int(duration.total_seconds())

        days = total // 86400
        total %= 86400

        hours = total // 3600
        total %= 3600

        minutes = total // 60
        seconds = total % 60

        if days:
            return f"{days} day {hours} hr"

        if hours:
            return f"{hours} hr {minutes} min"

        if minutes:
            return f"{minutes} min {seconds} sec"

        return f"{seconds} sec"
