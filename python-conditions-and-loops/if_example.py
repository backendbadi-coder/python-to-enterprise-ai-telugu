salary = 75000

if salary > 50000:
    print("Employee salary is above 50000")


salary = 30000

if salary > 50000:
    print("High salary")
else:
    print("Salary is below or equal to 50000")

salary = 75000

if salary >= 100000:
    print("Senior salary band")

elif salary >= 70000:
    print("Mid-level salary band")

elif salary >= 40000:
    print("Junior salary band")

else:
    print("Entry-level salary band")


age = 25

print(age == 25)
print(age != 25)
print(age > 18)
print(age < 18)
print(age >= 25)
print(age <= 25)


age = 30
salary = 75000

if age >= 25 and salary >= 50000:
    print("Employee meets both conditions")

experience = 2
certification = True

if experience >= 5 or certification:
    print("Employee meets at least one condition")


is_active = False

if not is_active:
    print("Employee is inactive")