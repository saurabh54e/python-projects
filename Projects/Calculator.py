# Simple Calculator in Python
def add(x, y):
    return x + y

def subtract(x, y):
    return x - y

def multiply(x, y):
    return x * y

def divide(x, y):
    if y == 0:
        return "Error! Division by zero."
    return x / y
def Exponential(x, y):
    return x ** y
def floor_division (x, y):
    if y == 0:
        return "Error! Division by zero."
    return x // y 
def Modulus(x, y):
    if y == 0:
        return "Error! Division by zero."
    return x % y
def celsius_to_fahrenheit(x):
    return (x * 9/5) + 32

def fahrenheit_to_celsius(x):
    return (x - 32) * 5/9
import math

def square_root(x):
    if x < 0:
        return "Error! Square root of a negative number is not defined."
    return math.sqrt(x)


def calculator():
    print("Select operation:")
    print("1. Addition")
    print("2. Subtraction")
    print("3. Multiplication")
    print("4. Division")
    print("5. Exponential")
    print("6. Floor Division")
    print("7. Modulus")
    print("8. Temperature Conversion")
    print("9. square_root")

    choice = input("Enter choice (1/2/3/4/5/6/7/8/9): ")

    if choice in ('1', '2', '3', '4', '5', '6', '7'):
        try:
            num1 = float(input("Enter first number: "))
            num2 = float(input("Enter second number: "))
        except ValueError:
            print("Invalid input! Please enter numbers only.")
            return
    
        

        if choice == '1':
            print(f"The result is: {add(num1, num2)}")
        elif choice == '2':
            print(f"The result is: {subtract(num1, num2)}")
        elif choice == '3':
            print(f"The result is: {multiply(num1, num2)}")
        elif choice == '4':
            print(f"The result is: {divide(num1, num2)}")
        elif choice == '5':
            print(f"The result is: {Exponential(num1, num2)}")
        elif choice == '6':
            print(f"The result is: {floor_division(num1, num2)}")
        elif choice == '7':
            print(f"The result is: {Modulus(num1, num2)}")
        elif choice == '8':
            print("Choose conversion:")
            print("a. celsius_to_fahrenheit")
            print("b. fahrenheit_to_celsius")
            sub_choice =  input("Enter choice (a/b): ").lower()

            if sub_choice in ('a', 'b'):
                try:
                    temp = float(input("Enter the temperature: "))
                except ValueError:
                    print("Invalid input! Please enter a number.")
                    return

                if sub_choice == 'a':
                    print(f"The result is: {celsius_to_fahrenheit(temp)} °F")
                elif sub_choice == 'b':
                    print(f"The result is: {fahrenheit_to_celsius(temp)} °C")
            else:
                print("Invalid choice for temperature conversion!")
    elif choice == '9':
        try:
            num = float(input("Enter the number: "))
            print(f"The result is: {square_root(num)}")
        except ValueError:
            print("Invalid input! Please enter a number.")
    else:
        print("Invalid choice! Please select a valid operation.")

if __name__ == "__main__":
    while True:
        calculator()
        cont = input("Do you want to perform another calculation? (yes/no): ").lower()
        if cont != 'yes':
            print("Goodbye!")
            break
