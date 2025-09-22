def book_seat(seats, booked, seat_number):
    if seat_number in booked:
        print("Seat", seat_number, "is already booked")
    else:
        booked.append(seat_number)
    return booked

def cancel_seat(seats, booked, seat_number):
    if seat_number in booked:
        booked.remove(seat_number)
    else:
        print("Seat", seat_number, "is not booked")
    return booked

def get_available_seats(seats, booked):
    available = []
    for s in seats:
        if s not in booked:
            available.append(s)
    return available

total_seats = 10
booked_seats = [2, 5, 7]

all_seats = []
for i in range(1, total_seats + 1):
    all_seats.append(i)

booked_seats = book_seat(all_seats, booked_seats, 3)
booked_seats = cancel_seat(all_seats, booked_seats, 5)

available = get_available_seats(all_seats, booked_seats)

print("Available seats:", available)
