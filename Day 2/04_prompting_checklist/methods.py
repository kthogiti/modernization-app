from decimal import Decimal, ROUND_HALF_UP
import math
import re


def celsius_to_fahrenheit(celsius: float) -> float:
    if isinstance(celsius, bool) or not isinstance(celsius, (int, float)):
        raise ValueError("Temperature must be numeric")
    if not math.isfinite(celsius):
        raise ValueError("Temperature must be finite")
    return celsius * 9 / 5 + 32


def normalize_customer_name(value: str) -> str:
    if not isinstance(value, str):
        raise ValueError("Name must be a string")
    normalized = re.sub(r"\s+", " ", value.strip())
    if not normalized:
        raise ValueError("Name cannot be empty")
    return normalized.title()


def calculate_employee_bonus(
    salary: Decimal, percentage: Decimal
) -> Decimal:
    if not isinstance(salary, Decimal) or not isinstance(percentage, Decimal):
        raise ValueError("Salary and percentage must be Decimal values")
    if not salary.is_finite() or not percentage.is_finite():
        raise ValueError("Values must be finite")
    if salary < 0 or percentage < 0:
        raise ValueError("Values must be non-negative")
    return (salary * percentage / Decimal("100")).quantize(
        Decimal("0.01"), rounding=ROUND_HALF_UP
    )


def calculate_pagination(
    total_records: int, page_number: int, page_size: int
) -> dict[str, int]:
    values = (total_records, page_number, page_size)
    if any(type(value) is not int for value in values):
        raise ValueError("Pagination inputs must be integers")
    if total_records < 0 or page_number < 1 or page_size < 1:
        raise ValueError("Invalid pagination parameters")
    total_pages = (total_records + page_size - 1) // page_size
    if page_number > max(total_pages, 1):
        raise ValueError("Page number exceeds available pages")
    return {
        "total_pages": total_pages,
        "offset": (page_number - 1) * page_size,
        "limit": page_size,
        "page_number": page_number,
    }


def is_eligible_for_promotion(
    performance_rating: int,
    years_in_role: int,
    mandatory_training_complete: bool,
) -> bool:
    if type(performance_rating) is not int or not 1 <= performance_rating <= 5:
        raise ValueError("Performance rating must be an integer from 1 to 5")
    if type(years_in_role) is not int or years_in_role < 0:
        raise ValueError("Years in role must be a non-negative integer")
    if type(mandatory_training_complete) is not bool:
        raise ValueError("Training completion must be a boolean")
    return (
        performance_rating >= 4
        and years_in_role >= 2
        and mandatory_training_complete
    )
