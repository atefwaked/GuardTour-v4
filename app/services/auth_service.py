import bcrypt

from sqlalchemy.orm import Session

from models.user import User


class AuthService:

    @staticmethod
    def authenticate(
        db: Session,
        username: str,
        password: str,
    ):

        user = (
            db.query(User)
            .filter(User.username == username)
            .first()
        )

        if not user:
            return None

        if not user.is_active:
            return None

        if not bcrypt.checkpw(
            password.encode(),
            user.password_hash.encode(),
        ):
            return None

        return user