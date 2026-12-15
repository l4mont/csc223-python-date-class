"""Provide a calendar date with a month-first interface."""

from datetime import date


class Date:
    """Wrap one valid date and expose its components as read-only properties."""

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
