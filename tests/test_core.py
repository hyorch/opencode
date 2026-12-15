import unittest

from split_bill.core import format_euros, parse_amount, split


class ParseAmountTests(unittest.TestCase):
    def test_euros_without_decimals(self):
        self.assertEqual(parse_amount("60"), 6000)

    def test_two_decimals_with_comma(self):
        self.assertEqual(parse_amount("12,50"), 1250)

    def test_one_decimal(self):
        self.assertEqual(parse_amount("12,5"), 1250)

    def test_surrounding_spaces(self):
        self.assertEqual(parse_amount(" 7,05 "), 705)

    def test_trims_cts_to_cents(self):
        self.assertEqual(parse_amount("0,07"), 7)

    def test_euro_sign(self):
        self.assertEqual(parse_amount("3,20 €"), 320)

    def test_empty_is_invalid(self):
        with self.assertRaises(ValueError):
            parse_amount("")

    def test_text_is_invalid(self):
        with self.assertRaises(ValueError):
            parse_amount("doce")

    def test_too_many_decimals_is_invalid(self):
        with self.assertRaises(ValueError):
            parse_amount("12,505")


class SplitTests(unittest.TestCase):
    def test_even_split(self):
        self.assertEqual(
            split(6000, ["Ana", "Luis", "Marta"]),
            {"Ana": 2000, "Luis": 2000, "Marta": 2000},
        )

    def test_remainder_is_not_shared(self):
        self.assertEqual(split(1000, ["Ana", "Luis", "Marta"]), {"Ana": 333, "Luis": 333, "Marta": 333})

    def test_preserves_order(self):
        self.assertEqual(list(split(300, ["Ana", "Luis"])), ["Ana", "Luis"])

    def test_no_people_is_invalid(self):
        with self.assertRaises(ValueError):
            split(6000, [])

    def test_negative_total_is_invalid(self):
        with self.assertRaises(ValueError):
            split(-1, ["Ana"])

    def test_duplicate_names_are_invalid(self):
        with self.assertRaises(ValueError):
            split(6000, ["Ana", "Ana"])


class FormatEurosTests(unittest.TestCase):
    def test_round_amount(self):
        self.assertEqual(format_euros(2000), "20,00 €")

    def test_cents_are_padded(self):
        self.assertEqual(format_euros(705), "7,05 €")

    def test_negative_amount(self):
        self.assertEqual(format_euros(-1250), "-12,50 €")


if __name__ == "__main__":
    unittest.main()
