def add(a, b):
    return a + b


result = add(10, 20)

print(result)


def calculate(a, b):
    addition = a + b
    subtraction = a - b

    return addition, subtraction


sum_result, difference = calculate(20, 10)

print(sum_result)
print(difference)

def calculate(a, b):
    addition = a + b
    subtraction = a - b

    return addition, subtraction


sum_result, difference = calculate(20, 10)

print("result:", calculate(20, 10))
print(sum_result)
print(difference)
