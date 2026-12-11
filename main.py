from carpool_system import CarpoolSystem


def main():
    system = CarpoolSystem()
    system.load_sample_data()

    while True:
        print("\n===== CARPOOL SYSTEM =====")
        print("1. View trips")
        print("2. Search trips")
        print("3. Publish a trip")
        print("4. Book a seat")
        print("5. Cancel a booking")
        print("6. View rider bookings")
        print("0. Exit")

        choice = input("Choose an option: ").strip()

        if choice == "1":
            system.view_trips()
        elif choice == "2":
            system.search_trips(
                input("Source: ").strip(), input("Destination: ").strip()
            )
        elif choice == "3":
            driver_name = input("Driver name: ").strip()
            source = input("Source: ").strip()
            destination = input("Destination: ").strip()
            departure_time = input("Departure time: ").strip()
            try:
                seats = int(input("Number of seats: ").strip())
                if seats <= 0:
                    print("Seats must be greater than zero.")
                else:
                    system.publish_trip(
                        driver_name, source, destination, departure_time, seats
                    )
            except ValueError:
                print("Please enter a valid whole number of seats.")
        elif choice == "4":
            try:
                trip_id = int(input("Trip ID: ").strip())
                rider_name = input("Rider name: ").strip()
                system.book_seat(trip_id, rider_name)
            except ValueError:
                print("Please enter a valid trip ID.")
        elif choice == "5":
            try:
                booking_id = int(input("Booking ID: ").strip())
                system.cancel_booking(booking_id)
            except ValueError:
                print("Please enter a valid booking ID.")
        elif choice == "6":
            rider_name = input("Rider name: ").strip()
            system.view_rider_bookings(rider_name)      # CHANGED: the system does the work
        elif choice == "0":
            print("Thank you for choosing us , Have a Good day!")
            break
        else:
            print("Invalid option. Please choose again.")


if __name__ == "__main__":
    main()
