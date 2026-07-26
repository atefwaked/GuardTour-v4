import os
import subprocess
import tempfile
from pathlib import Path

from sqlalchemy.orm import Session

from models.backup import Backup


class RestoreService:

    @staticmethod
    def restore(db: Session, backup_id: int):

        backup = (
            db.query(Backup)
            .filter(Backup.id == backup_id)
            .first()
        )

        if not backup:
            return {
                "success": False,
                "message": "Backup not found"
            }

        backup_path = Path(backup.backup_path)

        if not backup_path.exists():
            return {
                "success": False,
                "message": "Backup file not found"
            }

        # قراءة ملف النسخة الاحتياطية
        with open(backup_path, "r", encoding="utf-8") as f:
            sql = f.read()

        # حذف أوامر غير المدعومة فى PostgreSQL 16
        lines = []

        for line in sql.splitlines():

            if line.startswith("SET transaction_timeout"):
                continue

            lines.append(line)

        fixed_sql = "\n".join(lines)

        # إنشاء ملف مؤقت
        with tempfile.NamedTemporaryFile(
            mode="w",
            suffix=".sql",
            delete=False,
            encoding="utf-8"
        ) as tmp:

            tmp.write(fixed_sql)
            temp_file = tmp.name

        env = os.environ.copy()
        env["PGPASSWORD"] = os.getenv("DB_PASSWORD")

        command = [
            "psql",
            "-h", os.getenv("DB_HOST"),
            "-U", os.getenv("DB_USER"),
            "-d", os.getenv("DB_NAME"),
            "-v", "ON_ERROR_STOP=1",
            "-f", temp_file,
        ]

        try:

            result = subprocess.run(
                command,
                env=env,
                capture_output=True,
                text=True,
                check=True,
            )

            os.remove(temp_file)

            return {
                "success": True,
                "message": "Database restored successfully.",
                "output": result.stdout
            }

        except subprocess.CalledProcessError as ex:

            if os.path.exists(temp_file):
                os.remove(temp_file)

            return {
                "success": False,
                "message": ex.stderr if ex.stderr else str(ex)
            }