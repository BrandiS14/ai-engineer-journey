employee_name = input("Enter Employee Name: ")
employee_id = input("Enter Employee ID: ")
department = input("Enter Department: ")

with open("employees.txt","a") as file:
    file.write(f"Employee Name: {employee_name}\n")
    file.write(f"Employee ID: {employee_id}\n")
    file.write(f"Department: {department}\n\n")
print("Employee details saved successfully. ")