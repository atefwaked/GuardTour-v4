from sqlalchemy.orm import Session

from database.connection import SessionLocal
from models.user import User
from core.security import hash_password


USERNAME = "admin"
PASSWORD = "Admin@123"


def create_admin():
    db: Session = SessionLocal()

    try:
        user = db.query(User).filter(User.username == USERNAME).first()

        if user:
            print("Admin already exists.")
            return

        admin = User(
            username=USERNAME,
            password_hash=hash_password(PASSWORD),
            full_name="System Administrator",
            role="super_admin",
            is_active=True,
        )

        db.add(admin)
        db.commit()

        print("Super Admin created successfully.")

    finally:
        db.close()


if __name__ == "__main__":
    create_admin()
