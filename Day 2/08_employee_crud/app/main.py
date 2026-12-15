from fastapi import FastAPI, Request
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from sqlalchemy import event
from app.database import Base, engine
from app.repositories.employee_repository import DuplicateEmailError
from app.routers.employee_router import router
from app.services.employee_service import EmployeeNotFoundError

# SQLite foreign-key enforcement is enabled for future relational extensions.
@event.listens_for(engine, "connect")
def enable_sqlite_foreign_keys(dbapi_connection, connection_record):
    cursor = dbapi_connection.cursor()
    cursor.execute("PRAGMA foreign_keys=ON")
    cursor.close()


Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Employee Management API",
    description="Training CRUD API built with FastAPI, SQLAlchemy and SQLite",
    version="1.0.0",
)
app.include_router(router, prefix="/api/v1")


@app.exception_handler(EmployeeNotFoundError)
async def employee_not_found_handler(request: Request, exc: EmployeeNotFoundError):
    return JSONResponse(
        status_code=404,
        content={
            "success": False,
            "error": {"code": "EMPLOYEE_NOT_FOUND", "message": str(exc)},
        },
    )


@app.exception_handler(DuplicateEmailError)
async def duplicate_email_handler(request: Request, exc: DuplicateEmailError):
    return JSONResponse(
        status_code=409,
        content={
            "success": False,
            "error": {"code": "DUPLICATE_EMAIL", "message": str(exc)},
        },
    )


@app.exception_handler(RequestValidationError)
async def validation_error_handler(request: Request, exc: RequestValidationError):
    details = [
        {
            "field": ".".join(str(part) for part in error["loc"]),
            "message": error["msg"],
        }
        for error in exc.errors()
    ]
    return JSONResponse(
        status_code=422,
        content={
            "success": False,
            "error": {
                "code": "VALIDATION_ERROR",
                "message": "Request validation failed",
                "details": details,
            },
        },
    )


@app.get("/health", tags=["Health"])
def health():
    return {"status": "UP"}
