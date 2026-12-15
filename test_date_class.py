"""Check the public interface of the CSC 223 Date wrapper."""

import unittest
from unittest.mock import patch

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


class TestDatePart2(unittest.TestCase):
    """Verify operators, one-day changes, input and Part 1 compatibility."""

    def test_positive_subtraction(self):
        self.assertEqual(Date(4, 18, 2014) - Date(4, 10, 2014), 8)

    def test_negative_subtraction(self):
        self.assertEqual(Date(4, 10, 2014) - Date(4, 18, 2014), -8)

    def test_equal_date_subtraction(self):
        self.assertEqual(Date(4, 18, 2014) - Date(4, 18, 2014), 0)

    def test_subtraction_across_months_and_years(self):
        self.assertEqual(Date(5, 1, 2024) - Date(4, 30, 2024), 1)
        self.assertEqual(Date(1, 1, 2025) - Date(12, 31, 2024), 1)
        self.assertEqual(Date(2, 2, 2006) - Date(11, 10, 2003), 815)

    def test_subtraction_across_leap_day(self):
        self.assertEqual(Date(3, 1, 2024) - Date(2, 28, 2024), 2)
        self.assertEqual(Date(3, 1, 2023) - Date(2, 28, 2023), 1)

    def test_unsupported_subtraction_operands(self):
        for other in (1, "4/18/2014", None, object()):
            with self.subTest(other_type=type(other).__name__):
                with self.assertRaises(TypeError):
                    Date() - other

    def test_subtraction_leaves_operands_unchanged(self):
        first, second = Date(4, 18, 2014), Date(4, 10, 2014)
        first - second
        self.assertEqual(first.to_numeric_string(), "04/18/2014")
        self.assertEqual(second.to_numeric_string(), "04/10/2014")

    def test_increment_normal_day_and_identity(self):
        value = Date(4, 18, 2018)
        returned = value.increment()
        self.assertIs(returned, value)
        self.assertEqual((value.month, value.day, value.year), (4, 19, 2018))

    def test_increment_boundaries(self):
        cases = [((4, 30, 2024), (5, 1, 2024)),
                 ((1, 31, 2024), (2, 1, 2024)),
                 ((2, 28, 2023), (3, 1, 2023)),
                 ((2, 28, 2024), (2, 29, 2024)),
                 ((2, 29, 2024), (3, 1, 2024)),
                 ((12, 31, 2024), (1, 1, 2025))]
        for before, expected in cases:
            with self.subTest(before=before):
                value = Date(*before)
                self.assertIs(value.increment(), value)
                self.assertEqual((value.month, value.day, value.year), expected)

    def test_decrement_normal_day_and_identity(self):
        value = Date(4, 18, 2018)
        self.assertIs(value.decrement(), value)
        self.assertEqual((value.month, value.day, value.year), (4, 17, 2018))

    def test_decrement_boundaries(self):
        cases = [((5, 1, 2024), (4, 30, 2024)),
                 ((3, 1, 2023), (2, 28, 2023)),
                 ((3, 1, 2024), (2, 29, 2024)),
                 ((1, 1, 2025), (12, 31, 2024))]
        for before, expected in cases:
            with self.subTest(before=before):
                value = Date(*before)
                self.assertIs(value.decrement(), value)
                self.assertEqual((value.month, value.day, value.year), expected)

    def test_calendar_limits_preserve_original_date(self):
        for parts, operation in [((12, 31, 9999), "increment"),
                                 ((1, 1, 1), "decrement")]:
            with self.subTest(parts=parts):
                value = Date(*parts)
                with self.assertRaises(OverflowError):
                    getattr(value, operation)()
                self.assertEqual((value.month, value.day, value.year), parts)

    def test_custom_string_formats(self):
        for parts, expected in [((4, 18, 2018), "April 18, 2018"),
                                ((3, 5, 2024), "March 05, 2024"),
                                ((2, 29, 2024), "February 29, 2024"),
                                ((1, 1, 2025), "January 01, 2025")]:
            with self.subTest(parts=parts):
                self.assertEqual(str(Date(*parts)), expected)

    def test_string_conversion_does_not_print(self):
        with patch("builtins.print") as mock_print:
            text = str(Date(4, 18, 2018))
        self.assertEqual(text, "April 18, 2018")
        mock_print.assert_not_called()

    @patch("builtins.input", side_effect=["4", "18", "2018"])
    def test_from_input_creates_valid_date(self, mock_input):
        value = Date.from_input()
        self.assertEqual((value.month, value.day, value.year), (4, 18, 2018))
        self.assertEqual([call.args[0] for call in mock_input.call_args_list],
                         ["Month: ", "Day: ", "Year: "])

    def test_from_input_creates_distinct_objects(self):
        with patch("builtins.input", side_effect=["4", "18", "2018"] * 2):
            first, second = Date.from_input(), Date.from_input()
        self.assertIsNot(first, second)
        self.assertEqual(str(first), str(second))

    def test_from_input_rejects_nonnumeric_entries(self):
        for entries in (["abc"], ["4", "abc"], ["4", "18", "abc"]):
            with self.subTest(entries=entries):
                with patch("builtins.input", side_effect=entries):
                    with self.assertRaises(ValueError):
                        Date.from_input()

    def test_from_input_rejects_invalid_calendar_dates(self):
        for entries in (["13", "1", "2024"], ["4", "31", "2024"],
                        ["2", "29", "2023"]):
            with self.subTest(entries=entries):
                with patch("builtins.input", side_effect=entries):
                    with self.assertRaises(ValueError):
                        Date.from_input()

    def test_from_input_uses_subclass(self):
        class AppointmentDate(Date):
            pass
        with patch("builtins.input", side_effect=["2", "29", "2024"]):
            value = AppointmentDate.from_input()
        self.assertIsInstance(value, AppointmentDate)
        self.assertEqual(value.to_numeric_string(), "02/29/2024")

    def test_constructor_does_not_prompt(self):
        with patch("builtins.input") as mock_input:
            Date()
        mock_input.assert_not_called()


if __name__ == "__main__":
    unittest.main()
