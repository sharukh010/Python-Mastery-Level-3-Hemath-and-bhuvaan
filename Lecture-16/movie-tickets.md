# Capstone Project 1: Cinema Booking System

**Difficulty:** Intermediate to Advanced  
**Level:** Python Scholars Level III  
**Mode:** Built together in class  
**Topics:** Object-oriented programming: classes, constructors, encapsulation, inheritance, polymorphism, operator overloading, abstraction, exceptions and decorators

## Objective

Build a menu-driven Cinema Booking System in Python. The application lets a cinema book and cancel seats for two shows a day, compare and combine bookings, and report revenue.

## Problem Statement

A small cinema has one hall with **4 rows and 5 seats in each row**. It runs a **Morning** show and an **Evening** show, and each show has its own seat map. A free seat is shown as `.` and a booked seat as `X`.

The row decides the ticket type:

| Row | Ticket type | Price |
|---|---|---|
| R1, R2 | Regular | $10 |
| R3 | Premium | $10 + $5 lounge fee = $15 |
| R4 | VIP | $15 + $8 snack = $23 |

## 1. Project Structure

```text
cinema/
    main.py          menu and user input
    tickets.py       Ticket classes
    seat_map.py      SeatMap class
    booking.py       Booking class
    decorators.py    decorators
    exceptions.py    custom exceptions
```

Install the table library once with `pip install tabulate`.

## 2. Ticket Classes (`tickets.py`)

```text
Ticket (abstract)
 ├── RegularTicket
 └── PremiumTicket
      └── VIPTicket  <── also inherits SnackBenefit
```

### Ticket (abstract class)

- Private attributes: `row`, `col`, `base_price` (10)
- Getters: `get_row()`, `get_col()`, `get_base_price()`, `get_code()` (returns codes such as `R1C3`)
- Abstract methods: `calculate_price()`, `get_type()`
- `__str__` returns text such as `R4C3 - VIP - $23`

### Child classes

- `RegularTicket` returns the base price.
- `PremiumTicket` adds `lounge_fee` (5). Use `super()` in the constructor.
- `SnackBenefit` has a default constructor that sets `snack_name` to `"Popcorn Combo"` and `snack_price` to 8, and a method `serve_snack()`.
- `VIPTicket` inherits `PremiumTicket` and `SnackBenefit`, and calls both constructors.

## 3. SeatMap Class (`seat_map.py`)

Create the grid inside the constructor. Implement:

| Method | Responsibility |
|---|---|
| `__getitem__((row, col))` | Return the value of a seat |
| `__setitem__((row, col), value)` | Change the value of a seat |
| `__contains__(value)` | Check whether a value such as `.` exists in the hall |
| `__iter__()` | Give the seats one by one using `yield` |
| `__len__()` | Return the total number of seats |

A row or seat outside the hall must raise `InvalidSeatError`.

## 4. Booking Class (`booking.py`)

- A class variable gives every booking a unique `booking_id`, starting from 1.
- Private attributes: the customer name and the list of tickets.
- `Booking()` is the default case (customer `"Guest"`). `Booking("Asha")` passes a name. `Booking(source=other)` copies another booking.
- `set_customer(name)` rejects an empty name.
- Action methods: `add_tickets(*tickets)`, `remove_ticket(code)`, `total()`.
- `total()` calls `calculate_price()` on every ticket, without checking its type.

| Operator | Expected behaviour |
|---|---|
| `+` | Return a new booking with the tickets of both bookings. The originals do not change. |
| `-` | Remove the ticket with the given seat code and return it. |
| `==` | Check whether two bookings have the same total. |
| `>` | Check whether the first booking has a greater total. |
| `len()` | Number of tickets. |
| `[]` and `for` | Read the tickets. |
| `str()` | Print the booking with all tickets and the total. |

The combined booking made by `+` is a new object, so it also takes the next booking ID.

## 5. Decorators (`decorators.py`)

| Decorator | Used on | Behaviour |
|---|---|---|
| `log_action` | `book_tickets` | Print a message before and after the function |
| `count_attempts` | `book_tickets` | Count every booking attempt with a global variable |

Both must use `*args` and `**kwargs` and return the function's result.

## 6. Application Menu

Show this menu repeatedly until the user chooses to exit:

```text
========================================
       CINEMA BOOKING SYSTEM
========================================
1. Show Seat Map
2. Book Tickets
3. Cancel a Seat
4. View a Booking
5. Compare and Combine Bookings
6. Revenue Report
7. Exit
```

Keep the halls in a dictionary keyed by show number, and the bookings in a dictionary keyed by booking ID.

## 7. Business Rules and Validation

- A booked seat cannot be booked again.
- If any seat in a request is invalid or taken, **none** of the seats in that request are booked. (Change a deep copy first, then replace the hall.)
- The number of seats must be greater than 0.
- The show must be 1 or 2.
- A cancelled seat becomes free again.
- The revenue report lists every booking, then the revenue for each ticket type and the total.
- The program must never crash on wrong input.

Custom exceptions: `InvalidSeatError`, `SeatTakenError`, `BookingNotFoundError`, `SeatNotInBookingError`. Use `try`, `except`, `else`, `finally` and `raise`.

## 8. Sample Execution

The runs below happen one after another in a single session. The menu is left out to save space.

### Book tickets

```text
Enter your choice: 2
Attempt number: 1
[LOG] book_tickets started
Customer name: Asha
Choose show (1. Morning, 2. Evening): 1
Number of seats: 2
Seat 1 (row seat): 1 1
Seat 2 (row seat): 4 3
========== BOOKING 1 : Asha ==========
R1C1 - Regular - $10
R4C3 - VIP - $23
Total: $33
R4C3: Popcorn Combo will be served at your seat
[LOG] book_tickets finished
Done.
```

### Seat already booked

```text
Enter your choice: 2
Attempt number: 2
[LOG] book_tickets started
Customer name: Ravi
Choose show (1. Morning, 2. Evening): 1
Number of seats: 1
Seat 1 (row seat): 1 1
Error: Seat R1C1 is already booked
```

### Second booking

```text
Enter your choice: 2
Attempt number: 3
[LOG] book_tickets started
Customer name: Ravi
Choose show (1. Morning, 2. Evening): 1
Number of seats: 2
Seat 1 (row seat): 3 2
Seat 2 (row seat): 3 3
========== BOOKING 2 : Ravi ==========
R3C2 - Premium - $15
R3C3 - Premium - $15
Total: $30
[LOG] book_tickets finished
Done.
```

### Seat map

```text
Enter your choice: 1
Choose show (1. Morning, 2. Evening): 1
+----+------+------+------+------+------+
|    | C1   | C2   | C3   | C4   | C5   |
+====+======+======+======+======+======+
| R1 | X    | .    | .    | .    | .    |
+----+------+------+------+------+------+
| R2 | .    | .    | .    | .    | .    |
+----+------+------+------+------+------+
| R3 | .    | X    | X    | .    | .    |
+----+------+------+------+------+------+
| R4 | .    | .    | X    | .    | .    |
+----+------+------+------+------+------+
Free seats: 16 of 20
Done.
```

### Compare and combine

```text
Enter your choice: 5
First booking ID: 1
Second booking ID: 2
Booking 1 > Booking 2: True
Booking 1 == Booking 2: False
Combined seats: 4
Combined total: $63
Done.
```

### Cancel a seat and view the booking

```text
Enter your choice: 3
Booking ID: 1
Seat code (example R1C2): R1C1
Seat R1C1 cancelled. Refund: $10
Done.

Enter your choice: 4
Booking ID: 1
========== BOOKING 1 : Asha ==========
R4C3 - VIP - $23
Total: $23
Done.
```

### Revenue report

```text
Enter your choice: 6
Booking 1: Asha, Morning, 1 seat(s), $23
Booking 2: Ravi, Morning, 2 seat(s), $30
Revenue by seat type
VIP: $23
Premium: $30
Total revenue: $53
Done.
```

### Error handling

```text
Enter your choice: 4
Booking ID: 9
Error: Booking 9 not found

Enter your choice: abc
Invalid input: invalid literal for int() with base 10: 'abc'

Enter your choice: 2
Attempt number: 4
[LOG] book_tickets started
Customer name: Meena
Choose show (1. Morning, 2. Evening): 1
Number of seats: 1
Seat 1 (row seat): 5 1
Error: Row must be 1-4 and seat must be 1-5
```

### Exit

```text
Enter your choice: 7
Thank you for using the system!
```

## 9. Mandatory Concept Checklist

| OOP concept (Level III lecture) | Where you must use it |
|---|---|
| Modules, classes and objects (5) | Split the program into the files listed above |
| Default, parameterized and copy constructors (6) | `Booking` and `SnackBenefit` |
| Encapsulation, getters, setters and action methods (7) | `Ticket` and `Booking` |
| Single inheritance and `super()` (8) | `RegularTicket(Ticket)` |
| Multiple inheritance (9) | `VIPTicket(PremiumTicket, SnackBenefit)` |
| Multilevel inheritance (10) | `Ticket` → `PremiumTicket` → `VIPTicket` |
| Exception handling and custom exceptions (10) | Section 7 |
| Hierarchical and hybrid inheritance (11) | Two children of `Ticket`, combined with multiple inheritance |
| Polymorphism and variable arguments (11) | `calculate_price()` overriding and `add_tickets(*tickets)` |
| Special methods for your own collection (12) | `SeatMap` |
| Dictionaries holding class objects (13) | Halls, bookings and revenue by type |
| Operator overloading (11, 14) | `Booking` |
| Abstraction (15) | `Ticket` |
| Decorators (15) | Section 5 |

## 10. Build Order for Class

1. `exceptions.py` and `tickets.py`
2. `seat_map.py`
3. `booking.py`
4. `main.py` with options 1 to 4
5. Operator overloading and option 5
6. The revenue report (option 6)
7. `decorators.py`