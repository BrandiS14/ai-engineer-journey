class employee:
    def __init__(self,name, department, salary):
        self.name = name;
        self.department = department;
        self.salary = salary;
    def display(self):
        print("Employee Name: ", self.name)
        print("Employee Department: ",self.department)
        print("Employee Salary: ",self.salary)

Employee = employee("karthik","Software", 60000)
Employee.display()

        