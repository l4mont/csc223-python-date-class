"""Check the public interface of the CSC 223 Date wrapper."""

import unittest

from date_class import Date


class TestDate(unittest.TestCase):
    """Exercise valid dates, calendar boundaries and rejected changes."""

    def test_default(self):
        value = Date()
        self.assertEqual((value.month, value.day, value.year), (1, 1, 1900))

    def test_leap_day(self):
        value = Date(2, 29, 2024)
        self.assertEqual((value.month, value.day, value.year), (2, 29, 2024))

    def test_invalid_constructor(self):
        for parts in [(0, 1, 2024), (13, 1, 2024), (1, 0, 2024),
                      (4, 31, 2024), (2, 29, 2023), (1, 1, 0), (1, 1, 10000)]:
            with self.subTest(parts=parts), self.assertRaises(ValueError):
                Date(*parts)

    def test_read_only_properties(self):
        value = Date()
        for name in ("month", "day", "year"):
            with self.subTest(name=name), self.assertRaises(AttributeError):
                setattr(value, name, 2)

    def test_valid_replacement(self):
        value = Date(1, 31, 2023)
        value.set_date(2, 29, 2024)
        self.assertEqual((value.month, value.day, value.year), (2, 29, 2024))

    def test_failed_replacement_preserves_date(self):
        value = Date(1, 31, 2023)
        with self.assertRaises(ValueError):
            value.set_date(4, 31, 2024)
        self.assertEqual((value.month, value.day, value.year), (1, 31, 2023))
