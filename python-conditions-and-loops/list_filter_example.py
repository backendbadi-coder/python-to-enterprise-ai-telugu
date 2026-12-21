salaries = [30000, 45000, 60000, 80000, 95000]

high_salaries = []

for salary in salaries:

    if salary > 50000:
        high_salaries.append(salary)

print(high_salaries)

salaries = [30000, 45000, 60000, 80000, 95000]

high_salaries = [
    salary for salary in salaries if salary > 50000
]

print(high_salaries)

employees = [
    {"name": "Ravi", "salary": 75000},
    {"name": "Kiran", "salary": 45000},
    {"name": "Suresh", "salary": 90000},
    {"name": "Anil", "salary": 35000}
]

high_salary_employees = []

for employee in employees:

    if employee["salary"] >= 50000:
        high_salary_employees.append(employee)

for employee in high_salary_employees:
    print(employee["name"], employee["salary"])