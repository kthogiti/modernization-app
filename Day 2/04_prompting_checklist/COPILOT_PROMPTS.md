# Five prompts of increasing complexity

## 1. Celsius to Fahrenheit
```text
Implement celsius_to_fahrenheit(celsius: float) -> float.
Convert Celsius to Fahrenheit using F = C * 9/5 + 32.
Reject non-numeric and non-finite values. Include a docstring and tests.
```

## 2. Normalize a customer name
```text
Implement normalize_customer_name(value: str) -> str.
Trim leading/trailing whitespace, collapse internal whitespace to one
space, and apply title case. Reject non-string and empty values.
Add type hints, docstring and tests.
```

## 3. Employee bonus
```text
Implement calculate_employee_bonus(salary: Decimal, percentage: Decimal)
-> Decimal. Both inputs must be finite and non-negative. Calculate the
bonus using Decimal arithmetic and round to cents using ROUND_HALF_UP.
Add boundary and invalid-input tests.
```

## 4. Pagination
```text
Implement calculate_pagination(total_records, page_number, page_size).
All inputs must be integers (not bool); total_records >= 0 and the
other values > 0. Use ceiling division. Return total_pages, offset,
limit and page_number. Page 1 is valid for zero records; reject pages
beyond the last page. Add tests for boundaries.
```

## 5. Promotion eligibility
```text
Implement is_eligible_for_promotion(performance_rating, years_in_role,
mandatory_training_complete). Rating must be an integer from 1 to 5,
years_in_role must be non-negative, and training flag must be bool.
Eligible only when rating >= 4, years_in_role >= 2 and training is
complete. Reject invalid input. Add positive, negative and boundary tests.
```
