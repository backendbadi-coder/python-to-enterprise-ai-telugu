employees = []


def add_employee():
    employee_id = int(input("Enter employee ID: "))
    name = input("Enter employee name: ")
    department = input("Enter department: ")

    employee = {
        "id": employee_id,
        "name": name,
        "department": department
    }

    employees.append(employee)

    print("Employee added successfully!")


def view_employees():
    if not employees:
        print("No employees found")
        return

    for employee in employees:
        print("--------------------")
        print(f"ID: {employee['id']}")
        print(f"Name: {employee['name']}")
        print(f"Department: {employee['department']}")


def main():
    while True:
        print("\nEmployee Management System")
        print("1. Add Employee")
        print("2. View Employees")
        print("3. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            add_employee()
        elif choice == "2":
            view_employees()
        elif choice == "3":
            print("Goodbye!")
            break
        else:
            print("Invalid choice")


if __name__ == "__main__":
    main()