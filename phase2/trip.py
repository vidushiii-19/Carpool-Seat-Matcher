class Trip:
    """One published trip. A Trip controls its own seats (encapsulation)."""

    _next_id = 1 

    def __init__(self, driver, source, destination, departure_time, total_seats):
   
        self.__trip_id = Trip._next_id
        Trip._next_id += 1
        self.__driver = driver                  # a Driver object (has a .name)
        self.__source = source
        self.__destination = destination
        self.__departure_time = departure_time
        self.__total_seats = total_seats
        self.__seats_left = total_seats         # nobody has booked yet


    @property
    def trip_id(self):
        return self.__trip_id

    @property
    def driver(self):
        return self.__driver

    @property
    def source(self):
        return self.__source

    @property
    def destination(self):
        return self.__destination

    @property
    def departure_time(self):
        return self.__departure_time

    @property
    def total_seats(self):
        return self.__total_seats

    @property
    def seats_left(self):
        return self.__seats_left

    # ---------- Actions (the only way to change seats) ----------
    def has_free_seat(self):
        """True if at least one seat is free."""
        return self.__seats_left > 0

    def take_seat(self):
        """Reduce seats by 1. Returns True if done, False if the trip is full."""
        if self.__seats_left <= 0:
            return False
        self.__seats_left -= 1
        return True

    def return_seat(self):
        """Add 1 seat back. Never goes above total seats. Returns True if done."""
        if self.__seats_left >= self.__total_seats:
            return False
        self.__seats_left += 1
        return True

    def matches_route(self, source, destination):
        """True if this trip is on the given route (ignores spaces and capitals)."""
        return (self.__source.strip().lower() == source.strip().lower()
                and self.__destination.strip().lower() == destination.strip().lower())

    def __str__(self):
        return (f"Trip {self.__trip_id}: {self.__source} -> {self.__destination} | "
                f"Time: {self.__departure_time} | Driver: {self.__driver.name} | "
                f"Seats left: {self.__seats_left}/{self.__total_seats}")


# ---------- Quick self-test: run `python trip.py` ----------
if __name__ == "__main__":
    class FakeUser:                      # stand-in for Driver, only for this test
        def __init__(self, name):
            self.name = name

    t = Trip(FakeUser("Teju"), "Banashankari", "PES University", "08:00 AM", 2)
    print(t)
    print(t.take_seat(), t.take_seat(), t.take_seat())   # True True False (full)
    print(t.seats_left)                                   # 0
    print(t.return_seat(), t.return_seat(), t.return_seat())  # True True False (at total)
    print(t.matches_route(" banashankari ", "PES UNIVERSITY"))  # True
    try:
        t.seats_left = 99                # trying to cheat from outside
    except AttributeError:
        print("Cannot set seats_left directly (encapsulation works)")