employees = ["Ravi", "Kiran", "Suresh", "Anil"]

print(employees[0])
print(employees[1])
print(employees[2])
print(employees[-1])


employees = ["Ravi", "Kiran"]

employees.append("Sita")
print(employees)

employees.insert(1, "John")
print(employees)

employees.extend(["Anita", "Rahul"])
print(employees)

employees = ["Ravi", "Kiran"]

employees[1] = "Sita"

print(employees)

employees.remove("Ravi")
print(employees)

employees.append("John")
print(employees)

employees.pop()
print(employees)


employees = ["Ravi", "Kiran", "Sita", "Anil", "Priya"]

print(employees)

for employee in employees:
    print(employee)

for index, employee in enumerate(employees):
    print(index, employee)