a = input("Whats your name? ")
print("Hi,", a,"how are you?")
b = input()
print("That's Nice! How can I help you?")
c = input()
print("Select operation:")
print("1. Addition")
print("2. Subtraction")
print("3. Multiplication")
   
choice = input("Enter choice (1/2/3): ")
if choice in ('1', '2', '3'):
        
            num1 = float(input("Enter first number: "))
            num2 = float(input("Enter second number: "))
        
    
        

if choice == '1':
            print(f"The result is: {(int(num1) + int(num2))}")
elif choice == '2':
            print(f"The result is: {(int(num1) - num2)}")
elif choice == '3':
            print(f"The result is: {(int(num1) * int(num2))}")
else :
            print("Enter Correct Choice")
