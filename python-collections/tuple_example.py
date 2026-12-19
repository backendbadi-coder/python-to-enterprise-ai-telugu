employee_details = ("Ravi", 101, "Engineering")

print(employee_details)

print(employee_details[0])
print(employee_details[1])
print(employee_details[2])

numbers = (10, 20, 30, 20, 40, 20)

print(numbers.count(20))
print(numbers.index(30))

a = (10)
b = (10,1)

print(type(a))
print(type(b))

database_config = ("localhost", 5432, "employee_db")

host = database_config[0]
port = database_config[1]
database = database_config[2]

print(host)
print(port)
print(database)