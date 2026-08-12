seats = [["O" for _ in range(5)] for _ in range(5)]  # O = Available, X = Booked

def display_seats():
    print("Seats (O=Available, X=Booked):")
    for row in seats:
        print(" ".join(row))

def book_seat():
    row = int(input("Enter row (0-4): "))
    col = int(input("Enter column (0-4): "))
    if seats[row][col] == "O":
        seats[row][col] = "X"
        print("Seat booked!")
    else:
        print("Seat already taken.")

while True:
    print("\n1. Show Seats\n2. Book Ticket\n3. Exit")
    opt = input("Choice: ")
    if opt == '1':
        display_seats()
    elif opt == '2':
        book_seat()
    elif opt == '3':
        break
