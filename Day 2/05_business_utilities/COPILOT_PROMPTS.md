# Copilot Prompts – Business Utilities

## Currency rounding
```text
Implement round_currency(amount) using Decimal and ROUND_HALF_UP.
Accept int, float or Decimal; reject booleans, invalid and non-finite
values; return Decimal rounded to two decimal places. Include tests
for 125.456, 125.455, negative values and invalid input.
```

## Date-range validation
```text
Implement validate_date_range(start_date, end_date). Require date
instances (reject datetime if the contract is date-only), ensure
start_date <= end_date, return True when valid and raise ValueError
for invalid input. Add tests for equal, ordered and reversed dates.
```

## String normalization
```text
Implement normalize_string(value). Require str, trim edges, collapse
any internal whitespace to one ASCII space and lowercase. Reject
non-string input. Add tests for tabs, repeated spaces and empty input.
```

## Pagination
```text
Implement calculate_pagination(total_records, page_number, page_size).
Require true integers (not bool), non-negative total_records and
positive page/page_size. Use ceiling division and return total_pages,
offset, limit and page_number. Allow page 1 for zero records and reject
out-of-range pages. Add boundary tests.
```
