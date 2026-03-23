import sqlite3
import random
import string

# database initialization
def init_db():
    conn = sqlite3.connect('bookings.db')
    c = conn.cursor()
    c.execute('''CREATE TABLE IF NOT EXISTS bookings
                 (booking_ref TEXT PRIMARY KEY,
                  passport TEXT NOT NULL,
                  first_name TEXT NOT NULL,
                  last_name TEXT NOT NULL,
                  seat_row INTEGER NOT NULL,
                  seat_col TEXT NOT NULL)''')
    conn.commit()
    conn.close()

# input the book record
def insert_booking(ref, passport, first, last, row, col):
    conn = sqlite3.connect('bookings.db')
    c = conn.cursor()
    c.execute("INSERT INTO bookings VALUES (?,?,?,?,?,?)",
              (ref, passport, first, last, row, col))
    conn.commit()
    conn.close()

# delete the booking record
def delete_booking(ref):
    conn = sqlite3.connect('bookings.db')
    c = conn.cursor()
    c.execute("DELETE FROM bookings WHERE booking_ref=?", (ref,))
    conn.commit()
    conn.close()

# produce only number
def generate_unique_ref():
    conn = sqlite3.connect('bookings.db')
    c = conn.cursor()
    characters = string.ascii_uppercase + string.digits
    while True:
        ref = ''.join(random.choices(characters, k=8))
        c.execute("SELECT 1 FROM bookings WHERE booking_ref=?", (ref,))
        if not c.fetchone():
            conn.close()
            return ref

# change the function
def book_seat(seat_str, passport, first_name, last_name):
    row_idx, col_idx = seat_to_index(seat_str)
    if row_idx is None:
        return "invalid seat number"
    if seats[row_idx][col_idx] == 'F':
        # produce only number
        ref = generate_unique_ref()
        #change the current status of seat
        seats[row_idx][col_idx] = ref
        # input the database
        insert_booking(ref, passport, first_name, last_name, row_idx+1, COLUMNS[col_idx])
        return f"book successfully your number is：{ref}"
    elif isinstance(seats[row_idx][col_idx], str) and seats[row_idx][col_idx] not in ('F','S'):
        return "this seat is already been booked"
    elif seats[row_idx][col_idx] == 'S':
        return "storage area can't be booked"
    else:
        return "error"

# change the free_seat function
def free_seat(seat_str):
    row_idx, col_idx = seat_to_index(seat_str)
    if row_idx is None:
        return "invalid seat number"
    current = seats[row_idx][col_idx]
    if current not in ('F','S'):
        # delete from the database
        delete_booking(current)
        seats[row_idx][col_idx] = 'F'
        return "cancel successfullhy"
    elif current == 'F':
        return "this seat is free"
    elif current == 'S':
        return "storage area can't be booked"
    else:
        return "error"

# change show_booking_status，and show R for already booked seat
def show_booking_status():
    print("\n current seat status（F=free R=already booked S=storage area）：")
    print("    " + "  ".join(COLUMNS))
    for row in range(80):
        if row % 10 == 0:
            print(f"\n{row+1:2d}-{min(row+10,80)}:")
        row_str = f"{row+1:3d}  "
        for col in range(6):
            cell = seats[row][col]
            if cell not in ('F','S'):
                display = 'R'
            else:
                display = cell
            row_str += display + "   "
        print(row_str)
    print()
