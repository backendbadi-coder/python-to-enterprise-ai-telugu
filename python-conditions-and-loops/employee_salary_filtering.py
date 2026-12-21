employees = [
    {
        "id": 101,
        "name": "Ravi",
        "department": "Engineering",
        "salary": 75000,
        "active": True
    },
    {
        "id": 102,
        "name": "Kiran",
        "department": "HR",
        "salary": 45000,
        "active": True
    },
    {
        "id": 103,
        "name": "Suresh",
        "department": "Engineering",
        "salary": 90000,
        "active": True
    },
    {
        "id": 104,
        "name": "Anil",
        "department": "Finance",
        "salary": 35000,
        "active": False
    },
    {
        "id": 105,
        "name": "John",
        "department": "Engineering",
        "salary": 65000,
        "active": True
    }
]

def display_employees():
    print("\n--- All Employees ---")

    for index, employee in enumerate(employees, start=1):

        print(f"\nEmployee {index}")
        print(f"ID: {employee['id']}")
        print(f"Name: {employee['name']}")
        print(f"Department: {employee['department']}")
        print(f"Salary: {employee['salary']}")
        print(f"Active: {employee['active']}")

def filter_by_salary(min_salary):

    print(f"\nEmployees with salary >= {min_salary}")

    for employee in employees:

        if employee["salary"] >= min_salary:

            print(
                employee["name"],
                employee["salary"]
            )

def filter_by_department(department):

    print(f"\nEmployees in {department}")

    for employee in employees:

        if employee["department"].lower() == department.lower():

            print(employee["name"])

def display_inactive_employees():

    print("\n--- Inactive Employees ---")

    for employee in employees:

        if not employee["active"]:
            print(employee["name"])

def find_highest_paid_employee():

    if not employees:
        print("No employees found")
        return

    highest_paid = employees[0]

    for employee in employees:

        if employee["salary"] > highest_paid["salary"]:
            highest_paid = employee

    print("\nHighest Paid Employee")
    print(highest_paid["name"])
    print(highest_paid["salary"])

def main():

    while True:

        print("\n===== Employee Salary System =====")

        print("1. Display All Employees")
        print("2. Filter by Salary")
        print("3. Filter by Department")
        print("4. Display Inactive Employees")
        print("5. Find Highest Paid Employee")
        print("6. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":

            display_employees()

        elif choice == "2":

            try:
                salary = float(input("Enter minimum salary: "))
                filter_by_salary(salary)

            except ValueError:
                print("Please enter a valid salary")

        elif choice == "3":

            department = input("Enter department: ")
            filter_by_department(department)

        elif choice == "4":

            display_inactive_employees()

        elif choice == "5":

            find_highest_paid_employee()

        elif choice == "6":

            print("Exiting application...")
            break

        else:

            print("Invalid choice. Try again.")


if __name__ == "__main__":
    main()