employee_departments = {
    "Engineering",
    "HR",
    "Finance",
    "Engineering",
    "HR"
}

print(employee_departments)

departments = {"Engineering", "HR", "Finance"}

departments.add("Marketing")

print(departments)

departments.remove("HR1")

print(departments)

departments.discard("Finance")
print(departments)

departments = {"Engineering", "HR", "Finance"}

departments.add("Marketing")

print(departments)

departments.discard("HR1")


team_a = {"Ravi", "Kiran", "Suresh"}
team_b = {"Kiran", "Anil", "David"}

# Common employees
print(team_a.intersection(team_b))

# All unique employees
print(team_a.union(team_b))

# Employees only in team A
print(team_a.difference(team_b))
