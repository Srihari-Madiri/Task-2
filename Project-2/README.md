# Python Expense Tracker

A simple, console-based Expense Tracker application written in Python. This project is built as part of the Decode Labs Python Programming Internship to demonstrate core programming concepts like state accumulation, input validation, control flow, loops, and defensive programming using the IPO (Input-Process-Output) model.

## Features

- **Continuous Audit Loop**: Prompts the user to enter multiple expenses continuously until they decide to quit.
- **State-Preserving Accumulator**: Maintains a running total of all entered expenses across iterations (`total += expense`).
- **Defensive Input Validation (Poka-Yoke)**: Implements type-safety checks to catch non-numeric inputs using `try-except` blocks, preventing the program from crashing and warning the user.
- **Graceful Shutdown**: Checks for a sentinel value (`'quit'`) in a case-insensitive manner to break the loop and safely end the execution.
- **Clean Summary Output**: Prints a formatted final total spent.

## Technologies Used

- Python 3.x
- Standard Library: `unittest`, `unittest.mock`, `sys`, `io`

## Concepts Demonstrated

- Accumulator Pattern (`total = total + new_expense`)
- Infinite Loops (`while True`) and Sentinel Break values (`break`)
- Exception Handling (`try...except ValueError`) for type safety
- String trimming and case conversion (`strip()`, `lower()`)
- Unit testing with mock inputs and stdout capturing

## Project Structure

```text
Project-2/
├── expense_tracker.py       # Core application logic
├── test_expense_tracker.py  # Unit test suite
├── .gitignore               # Ignored local files/caches
└── README.md                # Project documentation
```

## How to Run

1. Open a command prompt or terminal in the project directory.
2. Run the script:
   ```bash
   python expense_tracker.py
   ```
3. Enter positive integer values to accumulate expenses, or type `quit` (case-insensitive) to see the final total.

## How to Run Tests

Verify implementation correctness by running the unit test suite:
```bash
python test_expense_tracker.py
```

## Author

Srihari Madiri
