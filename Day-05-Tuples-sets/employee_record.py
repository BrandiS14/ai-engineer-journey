employee = (
    input("Enter Employee Name: "),
    input("Enter Employee ID: "),
    input("Enter Employee Department: ")
)

print("\nEmployee Record")
print("--------------")

for data in employee:
    print(data)