
Math  = int(input("Enter the Math marks : "))
Science = int(input("Enter the Science marks : "))
English = int(input("Enter the English marks : "))

def calculate_total(Math, Science, English):
    return Math + Science + English

def calculate_average(total):
    return total/3


def display_result(total, average):
    print("Total marks: " + str(total))
    print("Average marks: " + str(average))

    if average >= 90:
        print("Grade: A")
    elif average >=75:
        print("Grade: B")
    elif average >60:
        print("Grade: C ")
    else:
        print("Grade: D")

total = calculate_total(Math, Science, English)
average = calculate_average(total)
display_result(total, average)



