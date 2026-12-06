# Restaurant Management System (C++)

![C++](https://img.shields.io/badge/C%2B%2B-11-00599C?logo=cplusplus&logoColor=white)
![Console](https://img.shields.io/badge/Interface-Console-informational)
![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)

A console restaurant ordering and billing system written in standard C++. Customers browse a menu by
category, add items to a cart, get automatic discounts and pay, while stock levels are tracked per item. It was
built to practise core C++: functions, loops, arrays, pointers and references.

## Features

- **Menu by category:** cold drinks, fast food, sandwiches, desserts and chocolates, shown in formatted
  tables.
- **Cart:** pick items and quantities; the running total updates as you go.
- **Stock tracking:** each item has a stock count that goes down with every order, and items are restocked after each completed payment.
- **Automatic discounts:** 5% on orders from $30, 10% from $50 and 15% from $100.
- **Bill and payment:** an itemised bill, payment entry and the change due.
- **Invalid choices** are caught with a clear message.

## Build and run

It uses only the standard library, so any C++11 compiler works on Windows, Linux or macOS.

**g++ (MinGW, Linux, macOS):**

```bash
g++ -std=c++11 -O2 -o restaurant Restaurant-Management-System.cpp
./restaurant          # Windows: restaurant.exe
```

**Visual Studio (Developer Command Prompt):**

```bat
cl /EHsc /std:c++14 Restaurant-Management-System.cpp
Restaurant-Management-System.exe
```

**Dev-C++ / Code::Blocks:** open `Restaurant-Management-System.cpp`, then *Compile & Run*.

## How it works

```
main ──► handleOrder ──► displaySectionItems ──► selectItem ──► addItemToCart
                                │
                                └──► applyDiscount ──► displayBill ──► processPayment
```

## Project structure

```
Restaurant-Management-System/
├── Restaurant-Management-System.cpp   # the whole program
├── README.md
└── LICENSE
```

## Author

**Inshal Raza Rabbani** · [GitHub](https://github.com/Inshal-Rabbani)

## License

[MIT](LICENSE)
