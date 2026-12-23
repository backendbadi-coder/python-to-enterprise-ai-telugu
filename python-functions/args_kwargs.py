def calculate_total(*args):
    print(args)
    print(sum(args))


calculate_total(10, 20, 30)
calculate_total(10, 20, 30, 40, 50)

def display_employee(**kwargs):
    for key, value in kwargs.items():
        print(f"{key}: {value}")


display_employee(
    name="Ravi",
    department="Engineering",
    salary=75000
)