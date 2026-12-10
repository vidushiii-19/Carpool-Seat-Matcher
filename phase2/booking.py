
class Booking:
    """One booking made by a rider for a trip."""

    _next_id = 1

    def __init__(self, rider, trip):
        self.__booking_id = Booking._next_id
        Booking._next_id += 1

        self.__rider = rider
        self.__trip = trip
        self.__status = "Confirmed"

    # Getter methods
    @property
    def booking_id(self):
        return self.__booking_id

    @property
    def rider(self):
        return self.__rider

    @property
    def trip(self):
        return self.__trip

    @property
    def status(self):
        return self.__status

    # Cancel booking
    def cancel(self):
        if self.__status != "Confirmed":
            return False

        self.__status = "Cancelled"
        return True

    # Check booking confirmation
    def is_confirmed(self):
        return self.__status == "Confirmed"

    # Display booking details
    def show_booking(self):
        return (
            f"Booking ID: {self.__booking_id} | "
            f"Rider: {self.__rider.name} | "
            f"Trip ID: {self.__trip.trip_id} | "
            f"Route: {self.__trip.source} -> "
            f"{self.__trip.destination} | "
            f"Status: {self.__status}"
        )


# Testing
if __name__ == "__main__":

    class FakeRider:
        def __init__(self, name):
            self.name = name

    class FakeTrip:
        def __init__(self):
            self.trip_id = 1
            self.source = "Bangalore"
            self.destination = "Mysore"

    rider = FakeRider("Teju")
    trip = FakeTrip()

    b = Booking(rider, trip)

    print(b.show_booking())
    print("Confirmed:", b.is_confirmed())

    print("Cancel:", b.cancel())
    print("Confirmed:", b.is_confirmed())

    print("Cancel again:", b.cancel())
    print(b.show_booking())
