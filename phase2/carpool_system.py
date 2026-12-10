from trip import Trip
from booking import Booking
from user import Driver, Rider


class CarpoolSystem:

    def __init__(self):
        self.trips = []
        self.bookings = []
        self.riders = {}

    # Load sample data
    def load_sample_data(self):
        driver1 = Driver("Tejaswini")
        driver2 = Driver("Vidushi")
        driver3 = Driver("Revathi")
        driver4 = Driver("Trupthi")

        trip1 = Trip(
            driver1, "Banashankari",
            "PES University", "08:00 AM", 3
        )

        trip2 = Trip(
            driver2, "Silk Board",
            "Majestic", "09:00 AM", 4
        )
    
        trip3 = Trip(
            driver3, "Indiranagar",
            "Brigade Road", "10:00 AM", 2
        )

        trip4 = Trip(
            driver4, "HSR Layout",
            "Bellandur", "11:00 AM", 5
        )

        self.trips.append(trip1)
        self.trips.append(trip2)
        self.trips.append(trip3)
        self.trips.append(trip4)

    # Publish a new trip
    def publish_trip(self, driver_name, source,
                     destination, time, seats):

        driver = Driver(driver_name)

        trip = Trip(
            driver, source, destination, time, seats
        )

        self.trips.append(trip)

        print("\nTrip published successfully!")
        print(trip)

    # View all trips
    def view_trips(self):
        if not self.trips:
            print("No trips available.")
            return

        print("\n----- AVAILABLE TRIPS -----")

        for trip in self.trips:
            print(trip)

    # Search trips
    def search_trips(self, source, destination):
        found = False

        print("\n----- SEARCH RESULTS -----")

        for trip in self.trips:
            if trip.matches_route(source, destination):
                print(trip)
                found = True

        if not found:
            print("No matching trips found.")

    # Book a seat
    def book_seat(self, trip_id, rider_name):

        trip = None

        for t in self.trips:
            if t.trip_id == trip_id:
                trip = t
                break

        if trip is None:
            print("Invalid trip ID.")
            return

        if not trip.has_free_seat():
            print("Sorry! No seats available.")
            return

        rider = self.riders.get(rider_name.lower())

        if rider is None:
            rider = Rider(rider_name)
            self.riders[rider_name.lower()] = rider

        # Check duplicate confirmed booking
        for booking in self.bookings:
            if (booking.rider.name.lower() == rider_name.lower()
                    and booking.trip.trip_id == trip_id
                    and booking.is_confirmed()):

                print("You have already booked this trip.")
                return

        if trip.take_seat():
            booking = Booking(rider, trip)
            self.bookings.append(booking)

            print("\nSeat booked successfully!")
            booking.show_booking()

    # Cancel booking
    def cancel_booking(self, booking_id):

        for booking in self.bookings:

            if booking.booking_id == booking_id:

                if booking.cancel():
                    booking.trip.return_seat()
                    print("Booking cancelled successfully!")
                else:
                    print("Booking already cancelled.")

                return

        print("Booking ID not found.")

    # View bookings of a rider
    def view_rider_bookings(self, rider_name):

        found = False

        print("\n----- RIDER BOOKINGS -----")

        for booking in self.bookings:

            if booking.rider.name.lower() == rider_name.lower():
                booking.show_booking()
                found = True

        if not found:
            print("No bookings found for this rider.")