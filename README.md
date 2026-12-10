# Carpool Seat Matcher

A simple command-line carpool application written in Python. Users can view and search trips, publish a trip, book a seat, cancel a booking, and view a rider’s bookings.

## Requirements

- Python 3

No third-party packages are required.

## Run the Application

Open a terminal in the folder containing `main.py` and run:

```bash
python main.py
```

The app displays a numbered menu. Type the number of the option you want and press Enter. For example, enter `1` to view trips.




## Menu Options

| Option | Action |
|--------|--------|
| 1 | View available trips |
| 2 | Search trips by source and destination |
| 3 | Publish a trip |
| 4 | Book a seat |
| 5 | Cancel a booking |
| 6 | View bookings for a rider |
| 0 | Exit |

## Project Files

- `main.py`: command-line menu and user input
- `carpool_system.py`: trip, rider and booking operations, including sample trip data
- `trip.py`: trip details and seat management
- `booking.py`: booking details and cancellation
- `user.py`: user, driver and rider classes
