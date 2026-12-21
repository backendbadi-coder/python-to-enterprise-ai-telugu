employees = ["Ravi", "Kiran", "Suresh", "Anil"]

for employee in employees:

    if employee == "Suresh":
        print("Employee found. Stopping search.")
        break

    print(employee)

    for number in range(1, 6):

        if number == 3:
            continue

    print(number)