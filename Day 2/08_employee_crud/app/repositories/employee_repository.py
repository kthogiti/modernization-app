from sqlalchemy import select
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session
from app.models.employee import Employee


class DuplicateEmailError(Exception):
    pass


class EmployeeRepository:
    def __init__(self, db: Session):
        self.db = db

    def create(self, data: dict) -> Employee:
        employee = Employee(**data)
        self.db.add(employee)
        try:
            self.db.commit()
            self.db.refresh(employee)
            return employee
        except IntegrityError as exc:
            self.db.rollback()
            raise DuplicateEmailError("Email already exists") from exc
        except Exception:
            self.db.rollback()
            raise

    def get_by_id(self, employee_id: int) -> Employee | None:
        return self.db.get(Employee, employee_id)

    def get_by_email(self, email: str) -> Employee | None:
        return self.db.scalar(select(Employee).where(Employee.email == email))

    def get_all(self, offset: int = 0, limit: int = 100) -> list[Employee]:
        statement = select(Employee).order_by(Employee.id).offset(offset).limit(limit)
        return list(self.db.scalars(statement).all())

    def update(self, employee: Employee, data: dict) -> Employee:
        for key, value in data.items():
            setattr(employee, key, value)
        try:
            self.db.commit()
            self.db.refresh(employee)
            return employee
        except IntegrityError as exc:
            self.db.rollback()
            raise DuplicateEmailError("Email already exists") from exc
        except Exception:
            self.db.rollback()
            raise

    def delete(self, employee: Employee) -> None:
        try:
            self.db.delete(employee)
            self.db.commit()
        except Exception:
            self.db.rollback()
            raise
