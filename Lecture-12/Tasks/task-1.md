# **Python OOP Project: Shopping Cart System**



Beginner to Intermediate

Operator Overloading



## **Objective**

Build a Shopping Cart System using Python classes and **operator overloading** to perform operations on shopping carts.

## **Problem Statement**

Create a Python application that manages shopping carts and allows users to combine carts, compare them, and calculate their total value using overloaded operators.

### **1. Product Class**

Create a class named `Product` with the following attributes:

- `id` – Integer
- `name` – String
- `price` – Float
- `quantity` – Integer

### **2. ShoppingCart Class**

Create a class named `ShoppingCart` with the following functionality:

**A. Add Products**

- Add products to the shopping cart.
- Store multiple products in a list.

**B. Operator Overloading Requirements**

Implement the following operators:

| Operator | Expected functionality                                         |
| -------- | -------------------------------------------------------------- |
| `+`      | Combine two shopping carts into a new cart.                    |
| `-`      | Remove a product from the cart using its ID.                   |
| `==`     | Check whether two carts have the same total value.             |
| `>`      | Check whether one cart has a greater total value than another. |
| `len()`  | Return the total number of products in the cart.               |
| `str()`  | Display all products and their details.                        |

### **3. Additional Requirements**

1. Create at least two shopping cart objects.
2. Add at least 5 products to each cart.
3. Calculate the total price of each cart.
4. Demonstrate every overloaded operator.
5. Handle cases where a product ID does not exist.
6. Do not modify the original carts when combining them using `+`.

## **Sample Output**

```
========== SHOPPING CART 1 ==========

1. Laptop - ₹50000 x 1
2. Mouse - ₹500 x 2
3. Keyboard - ₹1500 x 1

Total: ₹52500


========== SHOPPING CART 2 ==========

1. Monitor - ₹12000 x 1
2. Headphones - ₹2000 x 2

Total: ₹16000


========== OPERATOR OVERLOADING ==========

Combining Cart 1 and Cart 2...

Combined Cart Total: ₹68500

Removing Product ID 2...

Product removed successfully!

Cart 1 > Cart 2: True

Cart 1 == Cart 2: False

Number of products in Cart 1: 2
```

## **Rules**

- Use classes and objects.
- Use `__add__`, `__sub__`, `__eq__`, `__gt__`, `__len__`, and `__str__`.
- Do not use external libraries.
- Do not use global variables.
- Implement all functionalities yourself.

**Challenge:** Try completing the project without looking up solutions. Think carefully about what each overloaded operator should return.