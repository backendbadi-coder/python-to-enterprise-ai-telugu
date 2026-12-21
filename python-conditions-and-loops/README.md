# Lesson 04 – Python Conditions and Loops

## Topics Covered

- Conditional statements: `if`, `elif`, `else`
- Comparison operators
- Logical operators: `and`, `or`, `not`
- `for` loop
- `while` loop
- `range()` function
- `break` and `continue`
- `enumerate()` function
- List filtering
- List comprehension
- Employee Salary Filtering System

## Prerequisites

- Python 3.12+
- Basic understanding of Python variables and data types
- Basic understanding of Python collections

## Project Structure

```text
lesson-04-conditions-and-loops/
│
├── README.md
├── if_example.py
├── for_loop_example.py
├── while_loop_example.py
├── range_example.py
├── break_continue_example.py
├── enumerate_example.py
├── list_filtering.py
├── employee_salary_filtering.py
└── exercises.md
```

---

## 1. Conditional Statements

Conditional statements execute code based on whether a condition evaluates to `True` or `False`.

### 1.1 if Statement

```python
salary = 75000

if salary > 50000:
    print("Employee salary is above 50000")
```

### 1.2 if-else Statement

```python
salary = 30000

if salary > 50000:
    print("High salary")
else:
    print("Salary is below or equal to 50000")
```

### 1.3 if-elif-else Statement

```python
salary = 75000

if salary >= 100000:
    print("Senior salary band")
elif salary >= 70000:
    print("Mid-level salary band")
elif salary >= 40000:
    print("Junior salary band")
else:
    print("Entry-level salary band")
```

---

## 2. Comparison Operators

Comparison operators compare two values and return a Boolean result.

| Operator | Meaning | Example |
|---|---|---|
| `==` | Equal to | `a == b` |
| `!=` | Not equal to | `a != b` |
| `>` | Greater than | `a > b` |
| `<` | Less than | `a < b` |
| `>=` | Greater than or equal | `a >= b` |
| `<=` | Less than or equal | `a <= b` |

### Example

```python
age = 25

print(age == 25)
print(age != 25)
print(age > 18)
print(age < 18)
print(age >= 25)
print(age <= 25)
```

---

## 3. Logical Operators

Logical operators combine or reverse conditions.

| Operator | Meaning |
|---|---|
| `and` | Both conditions must be True |
| `or` | At least one condition must be True |
| `not` | Reverses the Boolean result |

### Examples

```python
age = 30
salary = 75000

if age >= 25 and salary >= 50000:
    print("Employee meets both conditions")
```

```python
experience = 2
certification = True

if experience >= 5 or certification:
    print("Employee meets at least one condition")
```

```python
is_active = False

if not is_active:
    print("Employee is inactive")
```

---

## 4. for Loop

A `for` loop iterates over items in an iterable such as a List, Tuple, String or Dictionary.

### 4.1 Iterate Through a List

```python
employees = ["Ravi", "Kiran", "Suresh", "Anil"]

for employee in employees:
    print(employee)
```

### 4.2 Iterate Through a Tuple

```python
departments = ("Engineering", "HR", "Finance")

for department in departments:
    print(department)
```

### 4.3 Iterate Through a String

```python
language = "Python"

for character in language:
    print(character)
```

### 4.4 Iterate Through a Dictionary

```python
employee = {
    "id": 101,
    "name": "Ravi",
    "department": "Engineering"
}

for key, value in employee.items():
    print(key, ":", value)
```

---

## 5. range() Function

The `range()` function generates a sequence of integers.

### Syntax

```python
range(start, stop, step)
```

| Parameter | Description |
|---|---|
| start | Starting number (default 0) |
| stop | Ending boundary (excluded) |
| step | Increment or decrement (default 1) |

### 5.1 Single Argument

```python
for number in range(5):
    print(number)
```

Output:

```text
0
1
2
3
4
```

### 5.2 Start and Stop

```python
for number in range(1, 6):
    print(number)
```

### 5.3 Step

```python
for number in range(2, 11, 2):
    print(number)
```

### 5.4 Reverse Range

```python
for number in range(5, 0, -1):
    print(number)
```

**Note:** The stop value is excluded from the generated sequence.

---

## 6. while Loop

A `while` loop repeatedly executes a block of code as long as a condition remains `True`.

### 6.1 Basic Example

```python
count = 1

while count <= 5:
    print(count)
    count += 1
```

### 6.2 Employee Processing Example

```python
pending_employees = 3

while pending_employees > 0:
    print("Processing employee")
    pending_employees -= 1

print("All employees processed")
```

**Important:** Ensure that the loop condition eventually becomes False, otherwise an unintended infinite loop may occur.


---

## 7. break and continue

### 7.1 break

The `break` statement terminates the nearest enclosing loop.

```python
employees = ["Ravi", "Kiran", "Suresh", "Anil"]

for employee in employees:

    if employee == "Suresh":
        print("Employee found")
        break

    print(employee)
```

### 7.2 continue

The `continue` statement skips the remaining statements in the current iteration and moves to the next iteration.

```python
for number in range(1, 6):

    if number == 3:
        continue

    print(number)
```

### Difference

| Feature | break | continue |
|---|---|---|
| Behaviour | Terminates the loop | Skips current iteration |
| Next iteration | No | Yes |
| Use case | Stop searching | Skip unwanted records |

---

## 8. enumerate() Function

The `enumerate()` function provides both index and value while iterating over an iterable.

### 8.1 Basic Example

```python
employees = ["Ravi", "Kiran", "Suresh"]

for index, employee in enumerate(employees):
    print(index, employee)
```

Output:

```text
0 Ravi
1 Kiran
2 Suresh
```

### 8.2 Custom Starting Index

```python
employees = ["Ravi", "Kiran", "Suresh"]

for index, employee in enumerate(employees, start=1):
    print(index, employee)
```

Output:

```text
1 Ravi
2 Kiran
3 Suresh
```

---

## 9. List Filtering

List filtering selects elements that satisfy a particular condition.

### 9.1 Using for Loop

```python
salaries = [30000, 45000, 60000, 80000, 95000]

high_salaries = []

for salary in salaries:
    if salary > 50000:
        high_salaries.append(salary)

print(high_salaries)
```

Output:

```text
[60000, 80000, 95000]
```

### 9.2 Using List Comprehension

```python
salaries = [30000, 45000, 60000, 80000, 95000]

high_salaries = [
    salary for salary in salaries if salary > 50000
]

print(high_salaries)
```

### 9.3 Filter Employees by Salary

```python
employees = [
    {"name": "Ravi", "salary": 75000},
    {"name": "Kiran", "salary": 45000},
    {"name": "Suresh", "salary": 90000},
    {"name": "Anil", "salary": 35000}
]

high_salary_employees = [
    employee for employee in employees
    if employee["salary"] >= 50000
]

for employee in high_salary_employees:
    print(employee["name"], employee["salary"])
```

---

# 10. Practical Project – Employee Salary Filtering System

## Requirements

Build a menu-driven Employee Salary Filtering application with the following features:

1. Display all employees.
2. Filter employees by minimum salary.
3. Filter employees by department.
4. Display inactive employees.
5. Find the highest-paid employee.
6. Exit the application.

## Source Code

Create `employee_salary_filtering.py`.

```python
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
    print("\\n--- All Employees ---")

    for index, employee in enumerate(employees, start=1):
        print(f"\\nEmployee {index}")
        print(f"ID: {employee['id']}")
        print(f"Name: {employee['name']}")
        print(f"Department: {employee['department']}")
        print(f"Salary: {employee['salary']}")
        print(f"Active: {employee['active']}")


def filter_by_salary(min_salary):
    print(f"\\nEmployees with salary >= {min_salary}")

    for employee in employees:
        if employee["salary"] >= min_salary:
            print(employee["name"], employee["salary"])


def filter_by_department(department):
    print(f"\\nEmployees in {department}")

    for employee in employees:
        if employee["department"].lower() == department.lower():
            print(employee["name"])


def display_inactive_employees():
    print("\\n--- Inactive Employees ---")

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

    print("\\nHighest Paid Employee")
    print(highest_paid["name"])
    print(highest_paid["salary"])


def main():
    while True:
        print("\\n===== Employee Salary System =====")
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
```

## Run the Project

```bash
python employee_salary_filtering.py
```

## Concepts Used

| Concept | Application |
|---|---|
| List | Store employee records |
| Dictionary | Store employee details |
| if / elif / else | Menu selection and filtering |
| for loop | Process employee records |
| while loop | Repeat application menu |
| enumerate() | Display employee numbering |
| break | Exit the menu |
| Functions | Separate application operations |
| Exception handling | Handle invalid salary input |

---

# 11. Coding Exercises

Try solving these exercises independently.

1. Write a program to check whether a number is positive, negative or zero.
2. Print numbers from 1 to 20 using a for loop.
3. Print even numbers between 1 and 50.
4. Calculate the sum of numbers from 1 to 100.
5. Print all employees whose salary is greater than 60,000.
6. Find the highest salary in a list.
7. Skip inactive employees while displaying employee records.
8. Stop searching when employee ID 103 is found.
9. Display employee names with serial numbers starting from 1.

## Expected Learning Outcomes

After completing this lesson, you should be able to:

- Implement conditional logic.
- Use comparison and logical operators.
- Iterate through Python collections.
- Control loop execution using break and continue.
- Filter records using conditions.
- Use enumerate() for indexed iteration.
- Build simple menu-driven applications.

---

## Next Lesson – Lesson 05: Python Functions

Topics:

- Function definition and function calling
- Parameters and arguments
- Return values
- Default arguments
- Keyword arguments
- Positional arguments
- Variable-length arguments (`*args`, `**kwargs`)
- Lambda functions
- Local and global scope
- Employee Salary Calculator project