# List of dictionaries
employees = [
    {
        "id": 101,
        "name": "Ravi",
        "department": "Engineering",
        "skills": ["Python", "Java", "Spring Boot"]
    },
    {
        "id": 102,
        "name": "Kiran",
        "department": "HR",
        "skills": ["Recruitment", "Communication"]
    },
    {
        "id": 103,
        "name": "Suresh",
        "department": "Engineering",
        "skills": ["Python", "FastAPI", "PostgreSQL"]
    }
]


# Display all employees
def display_employees():
    print("\n--- Employee List ---")

    for employee in employees:
        print(f"ID: {employee['id']}")
        print(f"Name: {employee['name']}")
        print(f"Department: {employee['department']}")
        print(f"Skills: {employee['skills']}")
        print("--------------------")


# Search employee
def search_employee(employee_id):
    for employee in employees:
        if employee["id"] == employee_id:
            return employee

    return None


# Get unique departments
def get_departments():
    departments = set()

    for employee in employees:
        departments.add(employee["department"])

    return departments


# Get all unique skills
def get_all_skills():
    skills = set()

    for employee in employees:
        for skill in employee["skills"]:
            skills.add(skill)

    return skills


# Main application
def main():
    display_employees()

    employee = search_employee(101)

    if employee:
        print("\nEmployee Found:")
        print(employee)
    else:
        print("Employee not found")

    print("\nDepartments:")
    print(get_departments())

    print("\nUnique Skills:")
    print(get_all_skills())


if __name__ == "__main__":
    main()