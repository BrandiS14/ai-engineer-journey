def add(a,b):
    return a+b
def subtract(a,b):
    return a-b
def multiply(a,b):
    return a*b
def divide(a,b):
    if b==0:
        return "Error: Division by zero"
    else:
        return a/b
    
num1 = int(input("Enter First number: "))
num2 = int(input("Enter Second number: "))

Addition = add(num1,num2)
Subtraction = subtract(num1,num2)
Multiplication = multiply(num1,num2)
Division = divide(num1,num2)

print("Addition: "+ str(Addition))
print("Subtraction: "+ str(Subtraction))
print("Multiplication: "+ str(Multiplication))
print("Division: "+ str(Division))