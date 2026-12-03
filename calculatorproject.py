# 1. Functions (while ke bahar)
def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    if b == 0:
        return "Cannot divide by zero"
    return a / b


# 2. While loop
again = "yes"

while again == "yes":

    # 3. Input
    num1 = float(input("Enter first number: "))
    num2 = float(input("Enter second number: "))

    # 4. Menu
    print("1. Addition")
    print("2. Subtraction")
    print("3. Multiplication")
    print("4. Division")

    choice = int(input("Enter your choice: "))

    # 5. Conditions
    if choice == 1:
        print("Answer:", add(num1, num2))
    elif choice == 2:
        print("Answer:", subtract(num1, num2))
    elif choice == 3:
        print("Answer:", multiply(num1, num2))
    elif choice == 4:
        print("Answer:", divide(num1, num2))
    else:
        print("Invalid choice")

    # 6. Continue
    again = input("do you want to continue ? yes/no: ")
