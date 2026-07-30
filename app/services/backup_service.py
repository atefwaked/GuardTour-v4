import os
import subprocess
from datetime import datetime
from pathlib import Path

from sqlalchemy.orm import Session

from models.backup import Backup


class BackupService:

    BACKUP_DIR = "/backups"

    @staticmethod
    def create_database_backup(db: Session):

        Path(BackupService.BACKUP_DIR).mkdir(
            parents=True,
            exist_ok=True,
        )

        timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")

        filename = f"guardtour_{timestamp}.sql"

        filepath = os.path.join(
            BackupService.BACKUP_DIR,
            filename,
        )

        env = os.environ.copy()
        env["PGPASSWORD"] = os.getenv("DB_PASSWORD")

        command = [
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
            filepath,
        ]

        subprocess.run(
            command,
            env=env,
            check=True,
        )

        size = os.path.getsize(filepath)

        backup = Backup(
            file_name=filename,
            backup_type="Manual",
            backup_path=filepath,
            file_size=size,
            status="Completed",
        )

        try:
            db.add(backup)
            db.commit()
            db.refresh(backup)

            return backup

        except Exception:
            db.rollback()
            raise
