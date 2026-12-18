# Capstone Project: Vehicle Rental Management System

**Difficulty:** Intermediate  
**Topics:** Python OOP, Inheritance, Method Overriding, Polymorphism, Encapsulation, Constructors, and `super()`

## Objective

Build a menu-driven Vehicle Rental Management System using Python object-oriented programming. The application should allow a rental company to manage different types of vehicles, register customers, process rentals, calculate rental charges, and track vehicle returns.

The main goal is to demonstrate how inheritance and polymorphism can be used to model different vehicle types that share common features but behave differently when calculating rental costs.

## Problem Statement

A vehicle rental company offers different types of vehicles, such as cars, bikes, and trucks. Every vehicle has common information, including a registration number, brand, model, and rental price per day.

However, each vehicle type has its own additional properties and rental charges. For example, cars include an insurance fee, bikes include a maintenance fee, and trucks include a permit fee.

Develop an application that manages the company's vehicles and customers while applying the appropriate rental calculation for each vehicle type.

## 1. Vehicle Classes

Create a parent class named `Vehicle`.

It should contain the following attributes:

- `registration_number`
- `brand`
- `model`
- `price_per_day`

It should provide the following methods:

- `display_details()` – Display the vehicle's information.
- `calculate_rent(days)` – Return the rental amount for the specified number of days.

Create the following child classes:

### Car

Additional attribute:

- `number_of_seats`

Override `calculate_rent(days)` to include a fixed insurance fee of ₹500.

### Bike

Additional attribute:

- `engine_capacity`

Override `calculate_rent(days)` to include a fixed maintenance fee of ₹200.

### Truck

Additional attribute:

- `load_capacity`

Override `calculate_rent(days)` to include a fixed permit fee of ₹1,000.

Each child class must inherit from `Vehicle`, initialize its parent attributes using `super()`, and provide its own implementation of `calculate_rent()`.

## 2. Customer Management

Create a class named `Customer`.

It should contain:

- `customer_id`
- `name`
- `phone_number`

It should provide methods to:

- Display customer details.
- Rent a vehicle for a specified number of days.

A customer should be able to rent any supported type of vehicle.

## 3. Rental Management

Create a class named `RentalManager` to manage the overall rental process.

It should maintain:

- A list of all vehicles.
- A list of registered customers.
- A list of rental records.

Implement the following methods:

| Method | Responsibility |
|---|---|
| `add_vehicle(vehicle)` | Add a vehicle to the system. |
| `register_customer(customer)` | Register a new customer. |
| `display_available_vehicles()` | Display all vehicles currently available for rent. |
| `rent_vehicle(customer_id, registration_number, days)` | Rent a vehicle to a registered customer. |
| `return_vehicle(registration_number)` | Mark a rented vehicle as returned and available. |
| `display_rental_history()` | Display previous and current rental transactions. |

## 4. Rental Charge Rules

Calculate the total rental amount according to the vehicle type:

| Vehicle Type | Rental Charge |
|---|---|
| Car | `(price_per_day × days) + ₹500 insurance` |
| Bike | `(price_per_day × days) + ₹200 maintenance` |
| Truck | `(price_per_day × days) + ₹1,000 permit fee` |

**Example:**

A customer rents a car for 3 days at ₹2,000 per day.

- Base rental: ₹2,000 × 3 = ₹6,000
- Insurance fee: ₹500
- Total rental amount: ₹6,500

The rental manager should calculate the amount by calling the same `calculate_rent()` method on the selected vehicle object. Do not use separate vehicle-type conditions to calculate the charges.

## 5. Application Menu

Display the following menu repeatedly until the user chooses to exit:

```text
========================================
       VEHICLE RENTAL MANAGEMENT
========================================

1. Add Vehicle
2. Register Customer
3. Display Available Vehicles
4. Rent a Vehicle
5. Return a Vehicle
6. Display Rental History
7. Exit

Enter your choice:
```

## 6. Business Rules and Validation

The application must follow these rules:

- Every vehicle must have a unique registration number.
- Every customer must have a unique customer ID.
- Only registered customers can rent vehicles.
- A vehicle that is already rented cannot be rented again.
- Only available vehicles should appear in the available-vehicles list.
- A rental duration must be greater than zero.
- A vehicle should become available again after it is returned.
- Invalid menu choices and incorrect inputs should be handled gracefully.

Use encapsulation to control access to a vehicle's availability status.

## 7. Mandatory OOP Requirements

Your implementation must demonstrate:

- At least one parent class and three child classes.
- Inheritance using `super()`.
- Method overriding in all three child classes.
- Runtime polymorphism through a common method call.
- A collection containing objects of different child classes.
- Encapsulation for vehicle availability.
- Interaction between multiple classes.

For example, the rental manager should be able to process a list of different vehicle objects by calling `calculate_rent()` on each object without checking its type first.

## 8. Bonus Challenges

After completing the core requirements, implement these optional features:

1. **Late Return Charges:** Add an extra charge of ₹500 for every day beyond the agreed rental period.
2. **Long-Term Rental Discount:** Apply a 10% discount when a vehicle is rented for more than 7 days.
3. **Multiple Rentals:** Allow a customer to rent more than one vehicle.
4. **Invoice Generation:** Generate a detailed invoice for each rental.
5. **Vehicle Search:** Search vehicles by brand, model, or vehicle type.
6. **Data Persistence:** Store and retrieve vehicle, customer, and rental information using JSON files.

## Expected Outcome

By completing this project, you should be able to:

- Model real-world entities using Python classes.
- Reuse common attributes and methods through inheritance.
- Extend parent-class functionality in child classes.
- Implement method overriding.
- Apply runtime polymorphism to avoid unnecessary type-based conditionals.
- Design a small application involving multiple interacting classes.
