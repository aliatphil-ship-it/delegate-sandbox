import unittest

from src.duration import parse_duration


class VisibleDurationTests(unittest.TestCase):
    def test_hours_and_minutes(self):
        self.assertEqual(parse_duration("1h30m"), 5400)

    def test_single_units(self):
        self.assertEqual(parse_duration("45s"), 45)
        self.assertEqual(parse_duration("2m"), 120)
        self.assertEqual(parse_duration("3h"), 10800)
        self.assertEqual(parse_duration("2d"), 172800)

    def test_all_units(self):
        self.assertEqual(parse_duration("1d2h3m4s"), 93784)

    def test_zero(self):
        self.assertEqual(parse_duration("0s"), 0)

    def test_unit_letters_are_case_insensitive(self):
        self.assertEqual(parse_duration("1H30M"), 5400)

    def test_result_is_an_int(self):
        self.assertIs(type(parse_duration("5s")), int)

    def test_empty_string_is_invalid(self):
        with self.assertRaises(ValueError):
            parse_duration("")

    def test_number_without_unit_is_invalid(self):
        with self.assertRaises(ValueError):
            parse_duration("90")

    def test_unknown_unit_is_invalid(self):
        with self.assertRaises(ValueError):
            parse_duration("5w")

    def test_non_string_is_a_type_error(self):
        with self.assertRaises(TypeError):
            parse_duration(None)


if __name__ == "__main__":
    unittest.main()
