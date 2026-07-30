import os
import shutil
import subprocess
import tarfile
import tempfile
from datetime import datetime
from pathlib import Path

from sqlalchemy.orm import Session

from models.backup import Backup


class FullBackupService:

    PROJECT_PATH = Path("/app")
    BACKUP_DIR = Path("/backups")

    EXCLUDE = {
        ".git",
        "__pycache__",
        ".pytest_cache",
        ".venv",
        "node_modules",
        "backups",
    }

    @staticmethod
    def create_full_backup(db: Session):

        FullBackupService.BACKUP_DIR.mkdir(
            parents=True,
            exist_ok=True,
        )

        timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")

        work_dir = Path(tempfile.mkdtemp(prefix="guardtour_backup_"))

        try:

            #
            # Database Backup
            #

            sql_file = work_dir / "database.sql"

            env = os.environ.copy()
            env["PGPASSWORD"] = os.getenv("DB_PASSWORD", "")

            subprocess.run(
                [
                    "pg_dump",
                    "-h",
                    os.getenv("DB_HOST"),
                    "-U",
                    os.getenv("DB_USER"),
                    "-d",
                    os.getenv("DB_NAME"),
                    "--clean",
                    "--if-exists",
                    "-F",
                    "p",
                    "-f",
                    str(sql_file),
                ],
                env=env,
                check=True,
            )

            #
            # Copy Project
            #

            project_copy = work_dir / "project"

            shutil.copytree(
                FullBackupService.PROJECT_PATH,
                project_copy,
                ignore=shutil.ignore_patterns(
                    ".git",
                    "__pycache__",
                    "*.pyc",
                    ".pytest_cache",
                    ".venv",
                    "node_modules",
                    "backups",
                    "*.log",
                ),
            )

            print("Project copied.", flush=True)

            #
            # Compress
            #
            archive_name = f"GuardTour-FullBackup-{timestamp}.tar.gz"

            archive_path = FullBackupService.BACKUP_DIR / archive_name

            with tarfile.open(
                archive_path,
                "w:gz",
            ) as tar:

                tar.add(
                    work_dir,
                    arcname="GuardTour-FullBackup",
                )

            print("Archive created.", flush=True)

            size = archive_path.stat().st_size

            backup = Backup(
                file_name=archive_name,
                backup_type="Full System",
                backup_path=str(archive_path),
                file_size=size,
                status="Completed",
            )

            try:

                db.add(backup)
                db.commit()
                db.refresh(backup)

                print("Backup completed successfully.", flush=True)

                return backup

            except Exception:

                db.rollback()
                raise

        finally:

            if work_dir.exists():
                shutil.rmtree(
                    work_dir,
                    ignore_errors=True,
                )
