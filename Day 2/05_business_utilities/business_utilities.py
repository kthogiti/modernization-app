from datetime import date, datetime
from decimal import Decimal, InvalidOperation, ROUND_HALF_UP
import re


def round_currency(amount: int | float | Decimal) -> Decimal:
    if isinstance(amount, bool):
        raise ValueError("Amount must be numeric")
    try:
        value = Decimal(str(amount))
        if not value.is_finite():
            raise ValueError("Amount must be finite")
        return value.quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)
    except (InvalidOperation, TypeError, ValueError) as exc:
        if isinstance(exc, ValueError) and str(exc) == "Amount must be finite":
            raise
        raise ValueError("Invalid currency amount") from exc


def validate_date_range(start_date: date, end_date: date) -> bool:
    if (
        not isinstance(start_date, date)
        or isinstance(start_date, datetime)
        or not isinstance(end_date, date)
        or isinstance(end_date, datetime)
    ):
        raise ValueError("Both inputs must be date objects")
    if start_date > end_date:
        raise ValueError("Start date cannot be after end date")
    return True


def normalize_string(value: str) -> str:
    if not isinstance(value, str):
        raise ValueError("Input must be a string")
    return re.sub(r"\s+", " ", value.strip()).lower()


def calculate_pagination(
    total_records: int, page_number: int, page_size: int
) -> dict[str, int]:
    if any(type(v) is not int for v in (total_records, page_number, page_size)):
        raise ValueError("Inputs must be integers")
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
