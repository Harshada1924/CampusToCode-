
from datetime import datetime
from threading import Thread, Lock
from hotelutils import calculate_bill


# Q1: Room class
class Room:

    def __init__(self, room_no, room_type, charge):
        self.room_no = room_no
        self.room_type = room_type
        self.__charge = charge
        self.days = 0
        self.booking_date = None

    # Q2: Display room details
    def display(self):
        print("\nRoom Number:", self.room_no)
        print("Room Type:", self.room_type)
        print("Room Charge:", self.__charge)

    # Q3: Getter
    def get_charge(self):
        return self.__charge

    # Q3: Setter
    def set_charge(self, charge):
        if charge < 0:
            raise ValueError("Invalid room charge")
        self.__charge = charge

    # Q4, Q6 and Q7
    def book_room(self, days):

        if days <= 0:
            raise ValueError("Booking days must be positive")

        self.days = days
        self.booking_date = datetime.now()

    def total_bill(self):
        return calculate_bill(self.__charge, self.days)

    # Q7
    def display_date(self):
        print("Booking Date:", self.booking_date)

    # Q9: Operator overloading
    def __add__(self, other):
        return self.__charge + other.__charge


# Q5: Hotel container class
class Hotel:

    def __init__(self):
        self.rooms = []
        self.lock = Lock()

    def add_room(self, room):
        with self.lock:
            self.rooms.append(room)
            print("Room booked successfully!")

    def display_all(self):
        for room in self.rooms:
            room.display()
            print("Booking Days:", room.days)
            print("Total Bill:", room.total_bill())
            room.display_date()


# Q10: Thread function
def reservation(hotel, room_no, room_type, charge, days):

    try:
        room = Room(room_no, room_type, charge)
        room.book_room(days)
        hotel.add_room(room)

    except ValueError as e:
        print("Error:", e)


# Main program
if __name__ == "__main__":

    hotel = Hotel()

    n = int(input("Enter number of reservations: "))

    threads = []

    for i in range(n):

        print("\nEnter Room Details")

        room_no = int(input("Enter Room Number: "))
        room_type = input("Enter Room Type: ")
        charge = float(input("Enter Room Charge: "))
        days = int(input("Enter Booking Days: "))

        # Create thread for each reservation
        t = Thread(
            target=reservation,
            args=(hotel, room_no, room_type, charge, days)
        )

        threads.append(t)

    # Start all threads
    for t in threads:
        t.start()

    # Wait for all threads
    for t in threads:
        t.join()

    # Display reservations
    print("\n----- ALL RESERVATIONS -----")
    hotel.display_all()

    # Q9: Operator overloading
    if len(hotel.rooms) >= 2:
        total = hotel.rooms[0] + hotel.rooms[1]
        print("\nCombined Room Charges:", total)