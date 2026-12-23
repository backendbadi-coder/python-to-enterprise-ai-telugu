employees = []


def add_employee(employee_id, name, department, salary):
    employee = {
        "id": employee_id,
        "name": name,
        "department": department,
        "salary": salary
    }

    employees.append(employee)
    print("Employee added successfully!")


def display_employees():
    if not employees:
        print("No employees found.")
        return

    for employee in employees:
        print(
            f"ID: {employee['id']}, "
            f"Name: {employee['name']}, "
            f"Department: {employee['department']}, "
            f"Salary: {employee['salary']}"
        )


def search_employee(employee_id):
    for employee in employees:
        if employee["id"] == employee_id:
            return employee

    return None


def calculate_average_salary():
    if not employees:
        return 0

    total = sum(employee["salary"] for employee in employees)

    return total / len(employees)


def find_highest_paid_employee():
    if not employees:
        return None

    return max(employees, key=lambda employee: employee["salary"])


def main():
    add_employee(101, "Ravi", "Engineering", 75000)
    add_employee(102, "Kiran", "HR", 45000)
    add_employee(103, "Suresh", "Engineering", 90000)

    print("\n--- All Employees ---")
    display_employees()

    print("\n--- Search Employee ---")
    employee = search_employee(102)
    print(employee)

    print("\n--- Average Salary ---")
    print(calculate_average_salary())

    print("\n--- Highest Paid Employee ---")
    print(find_highest_paid_employee())


if __name__ == "__main__":
    main()