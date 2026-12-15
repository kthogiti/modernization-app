from fastapi import APIRouter, Depends, Query, Response, status
from sqlalchemy.orm import Session
from app.database import get_db
from app.repositories.employee_repository import EmployeeRepository
from app.schemas.employee import EmployeeCreate, EmployeeResponse, EmployeeUpdate
from app.services.employee_service import EmployeeService

router = APIRouter(prefix="/employees", tags=["Employees"])


def get_service(db: Session = Depends(get_db)) -> EmployeeService:
    return EmployeeService(EmployeeRepository(db))


@router.post(
    "",
    response_model=EmployeeResponse,
    status_code=status.HTTP_201_CREATED,
    summary="Create an employee",
)
def create_employee(
    payload: EmployeeCreate,
    service: EmployeeService = Depends(get_service),
):
    return service.create(payload.model_dump())


@router.get("", response_model=list[EmployeeResponse], summary="List employees")
def list_employees(
    offset: int = Query(default=0, ge=0),
    limit: int = Query(default=100, ge=1, le=500),
    service: EmployeeService = Depends(get_service),
):
    return service.list(offset=offset, limit=limit)


@router.get("/{employee_id}", response_model=EmployeeResponse, summary="Get employee")
def get_employee(
    employee_id: int,
    service: EmployeeService = Depends(get_service),
):
    return service.get(employee_id)


@router.put("/{employee_id}", response_model=EmployeeResponse, summary="Replace employee")
def replace_employee(
    employee_id: int,
    payload: EmployeeCreate,
    service: EmployeeService = Depends(get_service),
):
    return service.update(employee_id, payload.model_dump())


@router.patch("/{employee_id}", response_model=EmployeeResponse, summary="Partially update employee")
def patch_employee(
    employee_id: int,
    payload: EmployeeUpdate,
    service: EmployeeService = Depends(get_service),
):
    changes = payload.model_dump(exclude_unset=True)
    return service.update(employee_id, changes)


@router.delete(
    "/{employee_id}",
    status_code=status.HTTP_204_NO_CONTENT,
    summary="Delete employee",
)
def delete_employee(
    employee_id: int,
    service: EmployeeService = Depends(get_service),
):
    service.delete(employee_id)
    return Response(status_code=status.HTTP_204_NO_CONTENT)
