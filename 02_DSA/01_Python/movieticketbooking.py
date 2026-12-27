"""Q1. Create a Movie class with Movie ID, Movie Name and Ticket Price. (4)
Q2. Create a Booking class for managing ticket bookings. (4)

Moderate (20 Marks)
Q3. Implement a method for seat booking. (4)
Q4. Implement Getter and Setter methods for the number of seats booked. (4)
Q5. Raise and handle an exception for duplicate seat booking. (4)
Q6. Generate a random Booking Number using the random module. (4)
Q7. Store booking date using the datetime module. (4)

Difficult (12 Marks)
Q8. Use multithreading to process multiple ticket bookings simultaneously. (4)
Q9. Create a module named ticket.py and import it into the program. (4)
Q10. Create and handle a custom exception for invalid ticket cancellation. (4)"""


import random
from datetime import datetime
from threading import Lock


# Q5: Custom exception for duplicate seats
class DuplicateSeatError(Exception):
    pass


# Q10: Custom exception for invalid cancellation
class InvalidCancellationError(Exception):
    pass


# Q1: Movie class
class Movie:

    def __init__(self, movie_id, movie_name, ticket_price):
        self.movie_id = movie_id
        self.movie_name = movie_name
        self.ticket_price = ticket_price

    def display(self):
        print("Movie ID:", self.movie_id)
        print("Movie Name:", self.movie_name)
        print("Ticket Price:", self.ticket_price)


# Q2: Booking class
class Booking:

    booked_seats = {}
    all_bookings = {}
    lock = Lock()

    def __init__(self, movie, seats):

        self.movie = movie
        self.seats = seats
        self.__seats_booked = 0

        # Q6: Generate unique random booking number
        with Booking.lock:
            while True:
                self.booking_no = random.randint(1000, 9999)
                if self.booking_no not in Booking.all_bookings:
                    break

        # Q7: Booking date
        self.booking_date = datetime.now()

    # Q3: Seat booking
    def book_seats(self):

        with Booking.lock:

            if self.movie.movie_id not in Booking.booked_seats:
                Booking.booked_seats[self.movie.movie_id] = []

            existing = Booking.booked_seats[self.movie.movie_id]

            # Q5: Check duplicate seats
            if len(self.seats) != len(set(self.seats)):
                raise DuplicateSeatError("Duplicate seat entered!")

            for seat in self.seats:
                if seat in existing:
                    raise DuplicateSeatError("Seat already booked!")

            existing.extend(self.seats)

            self.set_seats_booked(len(self.seats))

            Booking.all_bookings[self.booking_no] = self

            print("\nBooking Successful!")
            print("Booking Number:", self.booking_no)
            print("Booked Seats:", self.seats)
            print("Total Amount:", self.total_bill())
            print("Booking Date:", self.booking_date)

    # Q4: Getter
    def get_seats_booked(self):
        return self.__seats_booked

    # Q4: Setter
    def set_seats_booked(self, count):
        if count < 0:
            raise ValueError("Invalid seat count")
        self.__seats_booked = count

    # Calculate total bill
    def total_bill(self):
        return self.get_seats_booked() * self.movie.ticket_price

    # Q10: Cancel booking
    @classmethod
    def cancel_booking(cls, booking_no):

        with cls.lock:

            if booking_no not in cls.all_bookings:
                raise InvalidCancellationError(
                    "Invalid booking number!"
                )

            booking = cls.all_bookings[booking_no]

            for seat in booking.seats:
                cls.booked_seats[booking.movie.movie_id].remove(seat)

            del cls.all_bookings[booking_no]

            print("Booking cancelled successfully!")
