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

    def test_stored_leap_year(self):
        for year, expected in [(2024, True), (2023, False), (1900, False), (2000, True)]:
            with self.subTest(year=year):
                self.assertIs(Date(1, 1, year).is_leap_year(), expected)

    def test_supplied_leap_year(self):
        for year, expected in [(2024, True), (2023, False), (1900, False), (2000, True)]:
            with self.subTest(year=year):
                self.assertIs(Date.is_year_leap(year), expected)

    def test_stored_month_length(self):
        for month, year, days in [(1, 2024, 31), (4, 2024, 30),
                                  (2, 2024, 29), (2, 2023, 28)]:
            with self.subTest(month=month, year=year):
                self.assertEqual(Date(month, 1, year).last_day(), days)

    def test_supplied_month_length(self):
        for month, year, days in [(12, 2023, 31), (9, 2024, 30),
                                  (2, 2000, 29), (2, 1900, 28)]:
            with self.subTest(month=month, year=year):
                self.assertEqual(Date.last_day_of_month(month, year), days)

    def test_invalid_month_length_request(self):
        for month in (0, 13):
            with self.subTest(month=month), self.assertRaises(ValueError):
                Date.last_day_of_month(month, 2024)

    def test_numeric_format(self):
        self.assertEqual(Date(12, 25, 2021).to_numeric_string(), "12/25/2021")
        self.assertEqual(Date(3, 5, 2024).to_numeric_string(), "03/05/2024")

    def test_month_first_format(self):
        self.assertEqual(Date(12, 25, 2021).to_month_first_string(), "December 25, 2021")
        self.assertEqual(Date(3, 5, 2024).to_month_first_string(), "March 05, 2024")

    def test_day_first_format(self):
        self.assertEqual(Date(12, 25, 2021).to_day_first_string(), "25 December 2021")
        self.assertEqual(Date(3, 5, 2024).to_day_first_string(), "05 March 2024")


if __name__ == "__main__":
    unittest.main()
