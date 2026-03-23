#define the constants
ROWS = 80 #total row(1-80)
COLUMNS = ['A', 'B', 'C', 'D', 'E', 'F']

# initialize seat
seats = [['F' for _ in range(6)] for _ in range(80)]

# set up storage areas ont he aircraft
for row in range(76, 80):  
    for col in range(3, 6):  
        seats[row][col] = 'S'

def seat_to_index(seat_str):
# convert user's input into rows and columns
    seat_str = seat_str.strip().upper()
#input's length must be over or equal to 2
    if len(seat_str) < 2:
        return None, None
    #seperate the rows and the columns
    row_part = seat_str[:-1]
    col_part = seat_str[-1]
    #check the row whether is number and the letter of column is work
    if not row_part.isdigit() or col_part not in COLUMNS:
        return None, None
    row = int(row_part)
    if row < 1 or row > 80:
        return None, None
    col = COLUMNS.index(col_part)
    return row-1, col  

def check_availability(seat_str):
    row_idx, col_idx = seat_to_index(seat_str)
    if row_idx is None:
        return "invalid seat number"
    status = seats[row_idx][col_idx]
    if status == 'F':
        return "can be booked"
    elif status == 'R':
        return "alread booked"
    elif status == 'S':
        return "storage area can't be booked"
    else:
        return "error"

def book_seat(seat_str):
    row_idx, col_idx = seat_to_index(seat_str)
    if row_idx is None:
        return "invalid seat number"
    if seats[row_idx][col_idx] == 'F':
        seats[row_idx][col_idx] = 'R'
        return "book successful"
    elif seats[row_idx][col_idx] == 'R':
        return "seat is reserved can't be book again"
    elif seats[row_idx][col_idx] == 'S':
        return "storage area can't be booked"
    else:
        return "error"

def free_seat(seat_str):
    row_idx, col_idx = seat_to_index(seat_str)
    if row_idx is None:
        return "invalid seat number"
    if seats[row_idx][col_idx] == 'R':
        seats[row_idx][col_idx] = 'F'
        return "cancel successfully"
    elif seats[row_idx][col_idx] == 'F':
        return "seat is free"
    elif seats[row_idx][col_idx] == 'S':
        return "storage are cant't be canceled"
    else:
        return "error"

def show_booking_status():

    print("\n current status（F=free R=already booked S=storage area）：")
    # print the row and columns
    print("    " + "  ".join(COLUMNS))
    for row in range(80):
        if row % 10 == 0:
            print(f"\n{row+1:2d}-{min(row+10,80)}:")
        row_str = f"{row+1:3d}  " #the row will use 3 space
        for col in range(6):
            row_str += seats[row][col] + "   " #each status will use 4 letters
        print(row_str)
    print()

def main():
    while True:
        print("\n===== seat book system =====")
        print("1. check seat availability")
        print("2. book seat")
        print("3. cancel seat")
        print("4. show the status")
        print("5. quit")
        choice = input("please choose the actions（1-5）：").strip()
        if choice == '1':
            #check the avalible of seat
            seat = input("please enter the seat number：")
            result = check_availability(seat)
            print(result)
        elif choice == '2':
            #book the seat
            seat = input("please enter the seat number：")
            result = book_seat(seat)
            print(result)
        elif choice == '3':
            #cancel the seat
            seat = input("please enter the seat number：")
            result = free_seat(seat)
            print(result)
        elif choice == '4':
            #show all the status of seats
            show_booking_status()
        elif choice == '5':
            #quit the programme
            print("all done！")
            break
        else:
            print("invalid choose please choose again。")

if __name__ == "__main__":
    main()