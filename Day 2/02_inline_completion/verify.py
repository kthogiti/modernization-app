from employee_utility import EmployeeUtility


def main():
    utility = EmployeeUtility()
    assert utility.calculate_annual_salary(5000) == 60000
    assert utility.calculate_bonus(1000, 10) == 100
    assert utility.is_valid_employee_id("E123456") is True
    assert utility.is_valid_employee_id("123456") is False
    print("All checks passed.")


if __name__ == "__main__":
    main()
