try:
    Employee_name = input("Enter your name: ")
    Salary = float(input("Enter your salary: "))
    if Salary < 0:
        raise ValueError("Salary cannot be negative.")
    print("Employee Name:", Employee_name)
    print("Salary:", Salary)
except ValueError as error:
    print(error)
