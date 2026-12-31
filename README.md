![Restaurant Management System · C++ · 25 menu items · Tiered discounts](overview.png)

[Build and run](#build-and-run) · [Example order](#try-a-checkout) · [Billing rules](#how-the-bill-works)

A C++ console program that takes orders from a 25-item menu and prints an itemized bill. It checks available stock, applies one discount to the subtotal and returns change after payment.

[Source code](Restaurant-Management-System.cpp) · [Discount calculation](Restaurant-Management-System.cpp#L561-L586) · [License](LICENSE)

## Checkout tests

Run `python test_checkout.py` with Python 3 and GCC installed. The test builds the C++ program in a temporary directory, then checks the total and change for one, five and ten pizzas. These cases cover the full price, 5% and 10% discount bands.

## Try a checkout

Choose **3** for fast food, **12** for pizza, then **5** for the quantity. Enter **N** to finish ordering and **40** to pay.

| Five pizzas at $6 each | Amount |
| :--- | ---: |
| Subtotal | $30.00 |
| Discount at 5% | −$1.50 |
| **Total due** | **$28.50** |
| Payment | $40.00 |
| **Change** | **$11.50** |

## Build and run

The program uses the C++ standard library. From a terminal in the repository root, run the following commands with GCC or MinGW.

```sh
g++ -std=c++11 -O2 -o restaurant Restaurant-Management-System.cpp
./restaurant
```

On Windows, launch `restaurant.exe`. With the Visual Studio Developer Command Prompt, compile with `cl /EHsc /std:c++14 Restaurant-Management-System.cpp`.

To repeat the example with a POSIX shell, run this after compiling.

```sh
printf '3\n12\n5\nN\n40\n' | ./restaurant
```

## How the bill works

The menu groups items into cold drinks, desserts, fast food, chocolates and sandwiches. The cart keeps names, quantities and prices in parallel arrays. At checkout, the program applies the highest qualifying discount once.

| Subtotal | Discount |
| :--- | ---: |
| Below $30 | 0% |
| $30 to under $50 | 5% |
| $50 to under $100 | 10% |
| $100 and above | 15% |

The program keeps stock and orders in memory. The current selection logic reduces stock by one per selection, even when the quantity is larger. The bill uses the full quantity.

[Inshal Raza Rabbani](https://github.com/Inshal-Rabbani) · [MIT license](LICENSE)
