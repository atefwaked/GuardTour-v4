from datetime import datetime, time, timedelta

from sqlalchemy import Date, cast, func

from models.checkpoint import Checkpoint
from models.company import Company
from models.device import Device
from models.guard import Guard
from models.patrol_log import PatrolLog
from models.patrol_run import PatrolRun
from services.alert_service import AlertService
from services.patrol_run_service import PatrolRunService


class DashboardService:

    @staticmethod
    def get_dashboard_data(db):

        today_start = datetime.combine(
            datetime.today().date(),
            time.min,
        )

        total_guards = db.query(Guard).count()

        active_guards = db.query(Guard).filter(Guard.is_active.is_(True)).count()

        total_companies = db.query(Company).count()

        total_checkpoints = db.query(Checkpoint).count()

        running_patrols = PatrolRunService.count_running(db)

        completed_today = PatrolRunService.count_completed_today(
            db,
            today_start,
        )

        online_devices = db.query(Device).filter(Device.is_online.is_(True)).count()

        low_battery = db.query(Device).filter(Device.battery <= 20).count()

        active_runs = PatrolRunService.get_running(db)

        dashboard_runs = []

        for run in active_runs:

            total = (
                db.query(PatrolLog).filter(PatrolLog.patrol_run_id == run.id).count()
            )

            completed = (
                db.query(PatrolLog)
                .filter(
                    PatrolLog.patrol_run_id == run.id,
                    PatrolLog.scan_time.is_not(None),
                )
                .count()
            )

            next_log = (
                db.query(PatrolLog)
                .filter(
                    PatrolLog.patrol_run_id == run.id,
                    PatrolLog.scan_time.is_(None),
                )
                .order_by(PatrolLog.sequence_no.asc())
                .first()
            )

            dashboard_runs.append(
                {
                    "run": run,
                    "completed": completed,
                    "total": total,
                    "next": next_log,
                }
            )

        completed_runs = (
            db.query(PatrolRun)
            .filter(
                PatrolRun.started_at.is_not(None),
                PatrolRun.completed_at.is_not(None),
            )
            .all()
        )

        avg_duration = "-"

        if completed_runs:

            total_seconds = sum(
                int((run.completed_at - run.started_at).total_seconds())
                for run in completed_runs
            )

            avg = total_seconds // len(completed_runs)

            hours = avg // 3600
            minutes = (avg % 3600) // 60

            avg_duration = f"{hours}h {minutes}m"

        total_patrols = db.query(PatrolRun).count()

        completed_patrols = (
            db.query(PatrolRun).filter(PatrolRun.status == "Completed").count()
        )

        completion_rate = 0

        if total_patrols:
            completion_rate = round(
                completed_patrols * 100 / total_patrols,
                1,
            )

        today = datetime.today().date()

        chart_rows = (
            db.query(
                cast(PatrolRun.started_at, Date).label("day"),
                func.count(PatrolRun.id).label("count"),
            )
            .filter(PatrolRun.started_at >= today - timedelta(days=29))
            .group_by(cast(PatrolRun.started_at, Date))
            .order_by(cast(PatrolRun.started_at, Date))
            .all()
        )

        chart_labels = [str(r.day) for r in chart_rows]
        chart_values = [r.count for r in chart_rows]

        # Generate dashboard alerts
        AlertService.generate_system_alerts(db)

        latest_alerts = AlertService.latest(
            db,
            limit=10,
        )

        unread_alerts = AlertService.unread_count(db)

        return {
            "total_guards": total_guards,
            "active_guards": active_guards,
            "total_companies": total_companies,
            "total_checkpoints": total_checkpoints,
            "running_patrols": running_patrols,
            "completed_today": completed_today,
            "online_devices": online_devices,
            "low_battery": low_battery,
            "dashboard_runs": dashboard_runs,
            "avg_duration": avg_duration,
            "completion_rate": completion_rate,
            "chart_labels": chart_labels,
            "chart_values": chart_values,
            "latest_alerts": latest_alerts,
            "unread_alerts": unread_alerts,
        }
