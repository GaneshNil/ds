seats = []
for i in range(10):
    row = []
    for j in range(10):
        row.append(0)
    seats.append(row)

def display():
    for i in range(10):
        for j in range(10):
            if seats[i][j] == 0:
                print("O", end=" ")
            else:
                print("X", end=" ")
        print()
    print("O = Available, X = Booked")

while True:
    print("\n1.Book 2.Cancel 3.Check availability 4.Display 0.Exit")
    c = input("Choice: ")
    if c == "0":
        break
    if c == "4":
        display()
        continue
    if c not in ("1", "2", "3"):
        print("Invalid choice")
        continue
    try:
        r = int(input("Row (1-10): ")) - 1
        col = int(input("Seat (1-10): ")) - 1
    except ValueError:
        print("Enter numbers")
        continue
    if not (0 <= r < 10 and 0 <= col < 10):
        print("Invalid seat")
        continue
    if c == "1":
        if seats[r][col]:
            print("Already booked")
        else:
            seats[r][col] = 1
            print("Booking successful")
    elif c == "2":
        if seats[r][col]:
            seats[r][col] = 0
            print("Booking cancelled")
        else:
            print("Seat is not booked")
    else:
        if seats[r][col] == 1:
            print("Booked")
        else:
            print("Available")
