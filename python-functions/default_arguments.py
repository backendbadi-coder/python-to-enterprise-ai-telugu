def greet(name="Guest"):
    print(f"Hello, {name}!")


greet("Ravi")
greet()

def create_employee(name, department="Engineering"):
    print(name, department)


create_employee("Ravi")
create_employee("Kiran", "HR")

def display_employee(name, department, salary):
    print(name, department, salary)


display_employee(
    salary=75000,
    name="Ravi",
    department="Engineering"
)
