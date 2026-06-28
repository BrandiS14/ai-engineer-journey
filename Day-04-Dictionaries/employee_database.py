Employee = {
    "Name" : input("Enter Employee Name: "),
    "ID" : input("Enter Employee ID: "),
    "Department" : input("Enter Employee Department: "),
    "Salary" : float(input("Enter Employee salary: "))
}

for key, value in Employee.items():
    print(key, ":", value)