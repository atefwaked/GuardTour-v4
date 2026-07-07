from sqlalchemy import or_
from sqlalchemy.orm import Session

from models.company import Company


class CompanyService:

    @staticmethod
    def get_all(db: Session):
        return (
            db.query(Company)
            .order_by(Company.id.desc())
            .all()
        )

    @staticmethod
    def search(db: Session, keyword: str):
        return (
            db.query(Company)
            .filter(
                or_(
                    Company.company_code.ilike(f"%{keyword}%"),
                    Company.company_name.ilike(f"%{keyword}%"),
                    Company.mobile.ilike(f"%{keyword}%"),
                )
            )
            .order_by(Company.id.desc())
            .all()
        )

    @staticmethod
    def get(db: Session, company_id: int):
        return (
            db.query(Company)
            .filter(Company.id == company_id)
            .first()
        )

    @staticmethod
    def create(db: Session, data: dict):
        company = Company(**data)
        db.add(company)
        db.commit()
        db.refresh(company)
        return company

    @staticmethod
    def update(db: Session, company: Company, data: dict):
        for key, value in data.items():
            setattr(company, key, value)

        db.commit()
        db.refresh(company)

        return company

    @staticmethod
    def delete(db: Session, company: Company):
        db.delete(company)
        db.commit()