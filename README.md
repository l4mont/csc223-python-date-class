# Date Class, Parts 1 and 2

The Date wrapper stores one private datetime.date. Part 1 provides validated
construction, read-only components, complete-date replacement, calendar queries
and three display formats. Part 2 adds signed subtraction, one-day changes,
string conversion and construction from input.

## Run

Use Python 3; no external packages are required. Open PythonDateWrapper.pyproj
in Microsoft Visual Studio with Python support. The startup file runs the tests.
From the repository root:

    python -m unittest test_date_class.py
    python -m unittest discover

The complete suite contains 34 tests, including all 14 unchanged Part 1 tests.

## Part 2 design

- Subtraction: if the operand is a Date, subtract the wrapped dates and return
  the timedelta days; otherwise return NotImplemented.
- Increment/decrement: add/subtract timedelta(days=1), assign the valid result
  to the current object, and return self.
- String output: reuse the month-first formatter without printing.
- Input factory: prompt for month, day and year, convert each to int, then
  return cls(month, day, year). Allow ValueError to reach the caller.

Single-digit days retain Part 1 zero padding, such as March 05, 2024.
Postfix increment and decrement are intentionally excluded by the assignment.

## History and reports

The part1-complete branch preserves the completed Part 1 version at b9861f3.
Part 2 development is on date-special-methods and must be tested before merging
into main. Both report sets remain separately named in the repository root.
