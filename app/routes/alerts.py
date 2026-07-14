from fastapi import APIRouter
from database.connection import SessionLocal
from models.alert import Alert

router = APIRouter(
    prefix="/api/alerts",
    tags=["Alerts"]
)


@router.get("")
def get_alerts():

    db = SessionLocal()

    try:

        return (
            db.query(Alert)
            .order_by(Alert.created_at.desc())
            .limit(50)
            .all()
        )

    finally:

        db.close()