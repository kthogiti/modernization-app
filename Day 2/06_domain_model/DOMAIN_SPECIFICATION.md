# Business Specification – Employee Domain

An organization maintains employee records. An employee has an integer ID, name,
email, Decimal salary, department and postal address. A department has an ID,
name and optional description. Each employee belongs to one department and has
one address. Salary must be positive, names and mandatory address fields cannot
be blank, and email must be valid. API consumers should receive an EmployeeDTO
rather than the complete domain object graph. Repository access is abstracted.
A mapper converts between domain entity and DTO.
