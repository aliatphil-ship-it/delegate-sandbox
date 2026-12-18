import unittest

from src.duration import parse_duration


class AcceptanceDurationTests(unittest.TestCase):
    def test_components_may_come_in_any_order(self):
        self.assertEqual(parse_duration("30m1h"), 5400)
        self.assertEqual(parse_duration("4s3m2h1d"), 93784)

    def test_units_may_repeat_and_are_summed(self):
        self.assertEqual(parse_duration("1m1m"), 120)
        self.assertEqual(parse_duration("1h1h"), 7200)
        self.assertEqual(parse_duration("10s20s"), 30)

    def test_mixed_case_units(self):
        self.assertEqual(parse_duration("1D2h3M4S"), 93784)

    def test_whitespace_around_and_between_components(self):
        self.assertEqual(parse_duration("  1h30m  "), 5400)
        self.assertEqual(parse_duration("1h 30m"), 5400)
        self.assertEqual(parse_duration("1h\t30m"), 5400)
        self.assertEqual(parse_duration("1h\r\n30m"), 5400)
        self.assertEqual(parse_duration("\n1h30m\r\n"), 5400)
        self.assertEqual(parse_duration("1h 1h"), 7200)

    def test_whitespace_inside_a_component_is_invalid(self):
        for text in ("1 h30m", "1h30 m", "1\th", "1 0h"):
            with self.subTest(text=text):
                with self.assertRaises(ValueError):
                    parse_duration(text)

    def test_non_ascii_whitespace_is_invalid(self):
        for text in ("\u00a01h", "1h\u00a030m", "1h\u2003"):
            with self.subTest(text=text):
                with self.assertRaises(ValueError):
                    parse_duration(text)

    def test_blank_strings_are_invalid(self):
        for text in (" ", "\t\n", "   \r\n  "):
            with self.subTest(text=text):
                with self.assertRaises(ValueError):
                    parse_duration(text)

    def test_leading_zeros_are_fine(self):
        self.assertEqual(parse_duration("007s"), 7)
        self.assertEqual(parse_duration("01h00m"), 3600)
        self.assertEqual(parse_duration("000s"), 0)
        self.assertEqual(parse_duration("0d0h0m5s"), 5)
        self.assertEqual(parse_duration("0d0h0m0s"), 0)

    def test_malformed_strings_are_invalid(self):
        bad = ["h", "1h30", "30", "1hh", "1mm", "1h-30m", "-1h", "+1h", "1.5h", "1,5h", "1h,30m",
               "1h30m!", "1h and 30m", "1w", "1ms", "1sec", "1e3s", "h1", "1h+30m", "1h30m."]
        for text in bad:
            with self.subTest(text=text):
                with self.assertRaises(ValueError):
                    parse_duration(text)

    def test_non_ascii_digits_are_invalid(self):
        for text in ("\u0663s", "\uff11h", "1h\u0663\u0660m"):
            with self.subTest(text=text):
                with self.assertRaises(ValueError):
                    parse_duration(text)

    def test_non_string_inputs_are_type_errors(self):
        for value in (None, 90, 1.5, b"1h", bytearray(b"1h"), ["1h"], True):
            with self.subTest(value=value):
                with self.assertRaises(TypeError):
                    parse_duration(value)

    def test_very_large_values_do_not_overflow(self):
        self.assertEqual(parse_duration("99999999999999999999s"), 99999999999999999999)
        self.assertEqual(parse_duration("1000000d"), 86400000000)

    def test_results_are_plain_ints(self):
        for text in ("0s", "1h30m", "1d2h3m4s", "99999999999999999999s"):
            with self.subTest(text=text):
                self.assertIs(type(parse_duration(text)), int)


if __name__ == "__main__":
    unittest.main()
