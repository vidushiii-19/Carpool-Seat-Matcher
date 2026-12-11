# Carpool Seat Matcher

A simple command-line carpool application written in Python. Users can view and search trips, publish a trip, book a seat, cancel a booking, and view a rider’s bookings.

Built as a team mini project (Project 7) for **UQ26CA651A Programming with Python**, PES University, Department of Computer Applications. The project is developed in four phases:

| Phase | Topic | Where to read |
|-------|-------|---------------|
| 1 | Procedural programming (functions, loops, conditions, dictionaries) | [Phase 1: Procedural Version](#phase-1-procedural-version) |
| 2 | Object-oriented programming (classes and objects) | [Phase 2: Object-Oriented Version](#phase-2-object-oriented-version) |
| 3 | Error handling and testing | Planned |
| 4 | Flask web front end | Planned |

### About the phases

**Phase 1** is a single-file, menu-driven program. The program is a set of functions that run step by step, and the data (trips, bookings and ID counters) is stored in dictionaries. It demonstrates the three core operations: publishing a trip, booking a seat and cancelling a booking.

**Phase 2** rebuilds the same program using classes and objects. Each trip, booking, driver and rider becomes an object, and each class has one clear job and its own file. The operations, menu flow and checks follow Phase 1.

---

## Phase 1: Procedural Version

The first version of the project is a single-file program built with functions, loops, conditions and dictionaries. It has no classes. Phase 2 rebuilds the same operations using classes (see below).

### Run Phase 1

Requires Python 3.6 or later (the code uses f-strings). Run the Phase 1 file from its folder:

```bash
python phase1_procedural.py
```

Use the name of your Phase 1 file if it is different.

### Phase 1 Menu

| Option | Action |
|--------|--------|
| 1 | Publish a trip |
| 2 | View all trips |
| 3 | Search trips |
| 4 | Book a seat |
| 5 | Cancel a booking |
| 6 | View my bookings |
| 7 | Exit |

The three core operations are publishing a trip, booking a seat and cancelling a booking.

### Phase 1 Sample Trips

| Trip | Driver | Route | Departure | Seats |
|------|--------|-------|-----------|-------|
| 1 | Teju | Banashankari → PES University | 08:00 AM | 3 |
| 2 | Vidushi | Jayanagar → Electronic City | 09:30 AM | 2 |
| 3 | Tripthi | Banashankari → PES University | 08:30 AM | 1 |
| 4 | Revathi | Kengeri → Majestic | 07:45 AM | 4 |

### Phase 1 Data Structures

| Name | Type | Purpose |
|------|------|---------|
| `trips` | Dictionary of dictionaries, keyed by trip number | Stores driver, source, destination, time, total seats and seats left |
| `bookings` | Dictionary of dictionaries, keyed by booking number | Stores rider, trip number and status (confirmed or cancelled) |
| `counters` | Dictionary | Holds the next trip number and next booking number so every ID is unique |

Dictionaries give direct lookup by ID. `counters` is a dictionary so functions can update it without the `global` keyword.

### Phase 1 Functions

| Function | What it does |
|----------|--------------|
| `read_number` | Keeps asking until the user enters a valid whole number |
| `same_text` | Compares two texts ignoring spaces and capital letters |
| `add_trip` | Creates a trip with the next trip number and saves it |
| `print_trip` | Prints one trip in a single line |
| `load_sample_data` | Adds the sample trips at start |
| `show_menu` | Prints the menu |
| `publish_trip` | Takes trip details, validates them and saves the trip |
| `view_trips` | Prints all trips with seats left |
| `search_trips` | Shows trips on a route that still have free seats |
| `book_seat` | Checks the trip, seats and duplicates, then books a seat |
| `cancel_booking` | Marks a booking cancelled and returns the seat |
| `view_bookings` | Shows all bookings of one rider |
| `main` | Runs the menu in a loop and calls the right function |

### Phase 1 Rules

- Booking only succeeds if the trip exists, it has at least one free seat, and the same rider has no confirmed booking on that trip.
- Cancelling is refused if the booking does not exist or is already cancelled, so seats never go above the total.
- Publishing is refused if any detail is empty or the seat count is not more than 0.
- Place names and rider names are compared ignoring spaces and capital letters.
- Cancelled bookings are kept with the status "cancelled", not deleted.

### Phase 1 Demo Flow

1. View all trips.
2. Publish a new trip.
3. Search a route.
4. Book a seat, then view trips (seats left drop by 1).
5. Book the same trip again with the same name (refused).
6. Cancel the booking, then view trips (the seat is back).
7. Cancel the same booking again (refused).
8. Enter a wrong menu number.

### Phase 1 Limits

- Data is kept in memory only and resets every time the program runs.
- There is no login, so any booking number can be cancelled by anyone.
- Error handling is basic. Full error handling and testing are planned for Phase 3.

---

## Phase 2: Object-Oriented Version

This is the current version of the application. It rebuilds Phase 1 using classes and objects.

### Requirements

- Python 3

No third-party packages are required.

### Run the Application

Open a terminal in the folder containing `main.py` and run:

```bash
python main.py
```

The app displays a numbered menu. Type the number of the option you want and press Enter. For example, enter `1` to view trips.



### Menu Options

| Option | Action |
|--------|--------|
| 1 | View available trips |
| 2 | Search trips by source and destination |
| 3 | Publish a trip |
| 4 | Book a seat |
| 5 | Cancel a booking |
| 6 | View bookings for a rider |
| 0 | Exit |

### Project Files

- `main.py`: command-line menu and user input
- `carpool_system.py`: trip, rider and booking operations, including sample trip data
- `trip.py`: trip details and seat management
- `booking.py`: booking details and cancellation
- `user.py`: user, driver and rider classes

### OOP Concepts Used

| File | Main concept |
|------|--------------|
| `trip.py` | Encapsulation: seat data is private and only changed through the class's own methods |
| `booking.py` | Abstraction: other code calls simple actions like cancel without knowing how the status is stored |
| `user.py` | Inheritance and polymorphism: driver and rider classes extend the user class |
| `carpool_system.py` | Composition: the system holds trips and bookings |
| `main.py` | Menu only; talks to the system class |

Class and object are used in every class file.

### Differences from Phase 1

- Data and the functions that use it now live together inside classes.
- The code is split into one file per class group.
- The menu numbering and sample trips differ from Phase 1 (Phase 1 had 7 options with option 7 as Exit, and 4 sample trips).

---
