from sqlalchemy.orm import Session

from core.security import hash_password
from models.user import User
from schemas.user import UserCreate, UserUpdate


class UserService:

    @staticmethod
    def get_all(db: Session):
        return db.query(User).order_by(User.id).all()

    @staticmethod
    def get_by_id(db: Session, user_id: int):
        return db.query(User).filter(User.id == user_id).first()

    @staticmethod
    def get_by_username(db: Session, username: str):
        return db.query(User).filter(User.username == username).first()

    @staticmethod
    def create(db: Session, data: UserCreate):

        if UserService.get_by_username(db, data.username):
            raise ValueError("Username already exists")

        user = User(
            username=data.username,
            password_hash=hash_password(data.password),
            full_name=data.full_name,
            email=data.email,
            phone=data.phone,
            role=data.role,
            is_active=data.is_active,
        )

        db.add(user)
        db.commit()
        db.refresh(user)

        return user

    @staticmethod
    def update(db: Session, user_id: int, data: UserUpdate):

        user = UserService.get_by_id(db, user_id)

        if not user:
            return None

        user.full_name = data.full_name
        user.email = data.email
        user.phone = data.phone
        user.role = data.role
        user.is_active = data.is_active

        db.commit()
        db.refresh(user)

        return user

    @staticmethod
    def delete(db: Session, user_id: int):

        user = UserService.get_by_id(db, user_id)

        if not user:
            return False

        db.delete(user)
        db.commit()

        return True

    @staticmethod
    def change_password(db: Session, user_id: int, new_password: str):

        user = UserService.get_by_id(db, user_id)

        if not user:
            return False

        user.password_hash = hash_password(new_password)

        db.commit()

        return True

    @staticmethod
    def enable(db: Session, user_id: int):

        user = UserService.get_by_id(db, user_id)

        if not user:
            return False

        user.is_active = True
        db.commit()

        return True

    @staticmethod
    def disable(db: Session, user_id: int):

        user = UserService.get_by_id(db, user_id)

        if not user:
            return False

        user.is_active = False
        db.commit()

        return True
    @staticmethod
    def update(
        db: Session,
        user_id: int,
        full_name: str,
        email: str | None,
        phone: str | None,
        role: str,
        is_active: bool,
    ):

        user = UserService.get_by_id(db, user_id)

        if not user:
            return None

        user.full_name = full_name
        user.email = email
        user.phone = phone
        user.role = role
        user.is_active = is_active

        db.commit()
        db.refresh(user)

        return user