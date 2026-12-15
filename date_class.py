"""Provide a calendar date with a month-first interface."""

import calendar
from datetime import date, timedelta


class Date:
    """Wrap one valid date with read-only components and complete replacement.

    Support signed subtraction, in-place day changes, string output and input
    construction while keeping calendar validation in datetime.date.
    """

    def __init__(self, month: int = 1, day: int = 1, year: int = 1900) -> None:
        """Store month, day and year, raising ValueError for an invalid date."""
        self.__date = date(year, month, day)

    @property
    def month(self) -> int:
        """Return the stored month from 1 through 12."""
        return self.__date.month

    @property
    def day(self) -> int:
        """Return the stored day of the month."""
        return self.__date.day

    @property
    def year(self) -> int:
        """Return the stored year from 1 through 9999."""
        return self.__date.year

    def set_date(self, month: int, day: int, year: int) -> None:
        """Replace all components or raise ValueError and keep the old date."""
        new_date = date(year, month, day)
        self.__date = new_date

    def is_leap_year(self) -> bool:
        """Return whether the stored year has a February 29."""
        return self.is_year_leap(self.year)

    @staticmethod
    def is_year_leap(year: int) -> bool:
        """Return whether the supplied year is a Gregorian leap year."""
        return calendar.isleap(year)

    def last_day(self) -> int:
        """Return the last day number of the stored month."""
        return self.last_day_of_month(self.month, self.year)

    @staticmethod
    def last_day_of_month(month: int, year: int) -> int:
        """Return the month's length for year. Invalid months raise ValueError."""
        return calendar.monthrange(year, month)[1]

    def to_numeric_string(self) -> str:
        """Return the stored date as MM/DD/YYYY."""
        return self.__date.strftime("%m/%d/%Y")

    def to_month_first_string(self) -> str:
        """Return the date with the month name first, as in December 25, 2021."""
        return self.__date.strftime("%B %d, %Y")

    def to_day_first_string(self) -> str:
        """Return the date with the day first, as in 25 December 2021."""
        return self.__date.strftime("%d %B %Y")

    def __sub__(self, other: object) -> int:
        """Return the signed day difference, or NotImplemented for other types."""
        if not isinstance(other, Date):
            return NotImplemented
        return (self.__date - other.__date).days

    def increment(self) -> "Date":
        """Advance this object by one day and return self; may raise OverflowError."""
        self.__date += timedelta(days=1)
        return self

    def decrement(self) -> "Date":
        """Move this object back one day and return self; may raise OverflowError."""
        self.__date -= timedelta(days=1)
        return self

    def __str__(self) -> str:
        """Return month-first text, such as April 18, 2018, without printing."""
        return self.to_month_first_string()

    @classmethod
    def from_input(cls) -> "Date":
        """Prompt for month, day and year and return a new instance of cls.

        Convert each response to int. Nonnumeric responses and impossible
        calendar dates raise ValueError so the caller can handle them.
        """
        month = int(input("Month: "))
        day = int(input("Day: "))
        year = int(input("Year: "))
        return cls(month, day, year)
