# Employee Manager

employees = []

# Take input from the user
for i in range(5):
    name = input("Enter employee name: ")
    employees.append(name)

# Display employee list
print("\nEmployee List")
print("--------------")

for index , employee in enumerate(employees, start=1):
    print(index,employee)

# Display the total number of employees
print("\n Total number of employees : ", len(employees))


