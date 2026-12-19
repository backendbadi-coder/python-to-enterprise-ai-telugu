employees = [
    {
        "id": 101,
        "name": "Ravi",
        "department": "Engineering"
    },
    {
        "id": 102,
        "name": "Kiran",
        "department": "HR"
    },
    {
        "id": 103,
        "name": "Suresh",
        "department": "Finance"
    }
]

for employee in employees:
    print(
        employee["id"],
        employee["name"],
        employee["department"]
    )