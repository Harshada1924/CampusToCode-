
from movieticketbooking import (
    Movie,
    Booking,
    DuplicateSeatError,
    InvalidCancellationError
)

from threading import Thread


# Q1: Take movie details from user
print("----- MOVIE DETAILS -----")

movie_id = int(input("Enter Movie ID: "))
movie_name = input("Enter Movie Name: ")
ticket_price = float(input("Enter Ticket Price: "))

movie = Movie(movie_id, movie_name, ticket_price)

print("\n----- MOVIE INFORMATION -----")
movie.display()


# Q8: Function for multithreading
def process_booking(movie, seats):

    try:
        b = Booking(movie, seats)
        b.book_seats()

    except DuplicateSeatError as e:
        print("Booking Error:", e)

    except ValueError as e:
        print("Error:", e)


# Take number of bookings
n = int(input("\nEnter Number of Bookings: "))

threads = []

for i in range(n):

    print("\n----- BOOKING", i + 1, "-----")

    seats_input = input("Enter Seat Numbers (comma separated): ")

    # Convert string into list
    seats = [int(x.strip()) for x in seats_input.split(",")]

    # Validate positive seat numbers
    if any(seat <= 0 for seat in seats):
        print("Seat numbers must be positive!")
        continue

    # Create thread
    t = Thread(
        target=process_booking,
        args=(movie, seats)
    )

    threads.append(t)


# Start all threads
for t in threads:
    t.start()


# Wait for all threads
for t in threads:
    t.join()


# Display all bookings
print("\n----- ALL BOOKINGS -----")

for booking_no, booking in Booking.all_bookings.items():

    print("\nBooking Number:", booking_no)
    print("Movie Name:", booking.movie.movie_name)
    print("Seats:", booking.seats)
    print("Number of Seats:", booking.get_seats_booked())
    print("Total Bill:", booking.total_bill())
    print("Booking Date:", booking.booking_date)


# Q10: Cancellation
choice = input("\nDo you want to cancel a booking? (yes/no): ")

if choice.lower() == "yes":

    try:
        booking_no = int(input("Enter Booking Number: "))

        Booking.cancel_booking(booking_no)

    except InvalidCancellationError as e:
        print("Cancellation Error:", e)

# Display remaining bookings
print("\n----- FINAL BOOKINGS -----")

for booking_no, booking in Booking.all_bookings.items():
    print("Booking Number:", booking_no)
    print("Movie:", booking.movie.movie_name)
    print("Seats:", booking.seats)
    print("Total Bill:", booking.total_bill())
