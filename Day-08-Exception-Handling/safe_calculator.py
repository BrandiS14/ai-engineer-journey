try:
    num1 = int(input("Enter the first number: "))
    num2 = int(input("Enter the second number: "))

    print("Result", num1/num2)
except ZeroDivisionError:
    print("Cannot divide by zero.")
except ValueError:
    print("Invalid number entered.")