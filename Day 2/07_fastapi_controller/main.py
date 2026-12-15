from fastapi import FastAPI, HTTPException, Request, status
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse, Response
from schemas import EmployeeCreate, EmployeeUpdate, EmployeeResponse

app = FastAPI(title="Employee Controller Demo", version="1.0.0")
employees: dict[int, dict] = {}
next_id = 1


@app.exception_handler(RequestValidationError)
async def validation_exception_handler(request: Request, exc: RequestValidationError):
    return JSONResponse(
        status_code=422,
        content={
            "success": False,
            "error": {
                "code": "VALIDATION_ERROR",
                "message": "Request validation failed",
                "details": [
                    {"field": ".".join(str(part) for part in item["loc"]),
                     "message": item["msg"]}
                    for item in exc.errors()
                ],
            },
        },
    )


@app.exception_handler(HTTPException)
async def http_exception_handler(request: Request, exc: HTTPException):
    code = "EMPLOYEE_NOT_FOUND" if exc.status_code == 404 else "HTTP_ERROR"
    return JSONResponse(
        status_code=exc.status_code,
        content={
            "success": False,
            "error": {"code": code, "message": str(exc.detail)},
        },
    )


@app.get("/health")
def health():
    return {"status": "UP"}


@app.post("/employees", response_model=EmployeeResponse, status_code=status.HTTP_201_CREATED)
def create_employee(payload: EmployeeCreate):
    global next_id
    if any(item["email"] == str(payload.email) for item in employees.values()):
        raise HTTPException(status_code=409, detail="Email already exists")
    record = {"id": next_id, **payload.model_dump(mode="json")}
    employees[next_id] = record
    next_id += 1
    return record


@app.get("/employees", response_model=list[EmployeeResponse])
def list_employees():
    return list(employees.values())


@app.get("/employees/{employee_id}", response_model=EmployeeResponse)
def get_employee(employee_id: int):
    record = employees.get(employee_id)
    if record is None:
        raise HTTPException(status_code=404, detail="Employee does not exist")
    return record


@app.put("/employees/{employee_id}", response_model=EmployeeResponse)
def update_employee(employee_id: int, payload: EmployeeCreate):
    record = employees.get(employee_id)
    if record is None:
        raise HTTPException(status_code=404, detail="Employee does not exist")
    if any(
        item["email"] == str(payload.email) and key != employee_id
        for key, item in employees.items()
    ):
        raise HTTPException(status_code=409, detail="Email already exists")
    updated = {"id": employee_id, **payload.model_dump(mode="json")}
    employees[employee_id] = updated
    return updated


@app.patch("/employees/{employee_id}", response_model=EmployeeResponse)
def patch_employee(employee_id: int, payload: EmployeeUpdate):
    record = employees.get(employee_id)
    if record is None:
        raise HTTPException(status_code=404, detail="Employee does not exist")
    changes = payload.model_dump(exclude_unset=True, mode="json")
    updated = {**record, **changes}
    if any(
        item["email"] == updated["email"] and key != employee_id
        for key, item in employees.items()
    ):
        raise HTTPException(status_code=409, detail="Email already exists")
    employees[employee_id] = updated
    return updated


@app.delete("/employees/{employee_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_employee(employee_id: int):
    if employee_id not in employees:
        raise HTTPException(status_code=404, detail="Employee does not exist")
    del employees[employee_id]
    return Response(status_code=status.HTTP_204_NO_CONTENT)
