x = int(input("Enter Your age: "))

match x:

    case _ if x <= 0:
        print("Enter Valid age")
    case _ if x < 18:
        print("You are not eligible to vote")
    case _ if x >= 18:
        print("You can vote")