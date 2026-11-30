# Case Study 5 - Movie Ticket Booking
import asyncio
import datetime
import random


# Q9 - custom exceptions
class HouseFullError(Exception):
    pass


class InvalidSeatError(Exception):
    pass


# Q1 - Movie class
class Movie:
    def __init__(self, movie_id, title, duration):
        self.movie_id = movie_id
        self.title = title
        self.duration = duration

    # Q2 - display
    def display(self):
        print(f"{self.movie_id} | {self.title} | {self.duration} min")


# Q3 - Show class with private seats
class Show:
    PRICE = 200

    def __init__(self, movie, time_slot, seats):
        self.movie = movie
        self.time_slot = time_slot
        self.__available_seats = seats

    def get_seats(self):
        return self.__available_seats

    def set_seats(self, seats):
        if seats < 0:
            raise InvalidSeatError("Seats cannot be negative")
        self.__available_seats = seats

    def calculate_price(self, n):
        return n * self.PRICE

    # Q4 - business logic
    def book_seats(self, n):
        if n <= 0:
            raise InvalidSeatError("Seat count must be at least 1")             # Q6
        if n > self.__available_seats:
            raise HouseFullError(f"Only {self.__available_seats} seats left")   # Q6
        self.__available_seats -= n
        booking_id = "BK" + str(random.randint(10000, 99999))   # Q7 - random
        booked_at = datetime.datetime.now()                     # Q7 - datetime
        return booking_id, booked_at, self.calculate_price(n)

    def cancel_seats(self, n):
        if n <= 0:
            raise InvalidSeatError("Seat count must be at least 1")
        self.__available_seats += n

    def display(self):
        print(f"{self.movie.title} @ {self.time_slot} | Seats left: {self.__available_seats}")


# Q8 - inheritance + overriding
class PremiumShow(Show):
    RECLINER_PRICE = 450

    def calculate_price(self, n):              # overridden
        return n * self.RECLINER_PRICE


# Q5 - container class
class Theatre:
    def __init__(self, name):
        self.name = name
        self.shows = []

    def add_show(self, show):
        self.shows.append(show)

    def available_shows(self):
        return [s for s in self.shows if s.get_seats() > 0]

    def display_all(self):
        print(f"\n--- {self.name} ---")
        for s in self.shows:
            s.display()


# Q10 - asyncio: 3 customers booking concurrently
lock = asyncio.Lock()


async def customer_booking(name, show, n):
    await asyncio.sleep(random.uniform(0.5, 1.5))   # customer thinking time
    async with lock:
        try:
            bid, at, price = show.book_seats(n)
            print(f"{name}: {n} seat(s) booked | ID {bid} | {at:%H:%M:%S} | Rs. {price}")
        except (HouseFullError, InvalidSeatError) as e:
            print(f"{name}: Failed - {e}")


async def main_booking(show):
    await asyncio.gather(
        customer_booking("Aman", show, 3),
        customer_booking("Riya", show, 2),
        customer_booking("Karan", show, 4),
    )


# ---------------- Main ----------------
m1 = Movie(1, "Interstellar", 169)
m2 = Movie(2, "3 Idiots", 170)
m1.display()
m2.display()

s1 = Show(m1, "6:00 PM", 6)
s2 = PremiumShow(m2, "9:00 PM", 10)
s3 = Show(m2, "11:30 PM", 0)

theatre = Theatre("PVR Pune")
for s in (s1, s2, s3):
    theatre.add_show(s)
theatre.display_all()

# Q6 / Q9 - exception handling
for show, n in ((s3, 2), (s1, -1)):
    try:
        show.book_seats(n)
    except HouseFullError as e:
        print("House Full:", e)
    except InvalidSeatError as e:
        print("Invalid:", e)

bid, at, price = s2.book_seats(2)
print(f"\nPremium booking {bid}: Rs. {price} (recliner pricing)")
s2.cancel_seats(1)
print("After cancelling 1 premium seat:", s2.get_seats(), "seats left")

print("\nShows with seats:", [s.time_slot for s in theatre.available_shows()])

print("\nConcurrent bookings for 6:00 PM show (6 seats):")
asyncio.run(main_booking(s1))                  # Q10
theatre.display_all()
