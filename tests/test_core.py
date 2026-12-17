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

    def test_remainder_is_shared_in_order(self):
        shares = split(1000, ["Ana", "Luis", "Marta"])
        self.assertEqual(shares, {"Ana": 334, "Luis": 333, "Marta": 333})
        self.assertEqual(sum(shares.values()), 1000)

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

    def test_zero_discount_behaves_like_no_discount(self):
        self.assertEqual(
            split(6000, ["Ana", "Luis", "Marta"], discount_percent=0),
            split(6000, ["Ana", "Luis", "Marta"]),
        )

    def test_discount_is_applied_before_splitting(self):
        self.assertEqual(
            split(6000, ["Ana", "Luis"], discount_percent=10),
            {"Ana": 2700, "Luis": 2700},
        )

    def test_full_discount_gives_zero_to_everyone(self):
        self.assertEqual(
            split(6000, ["Ana", "Luis"], discount_percent=100),
            {"Ana": 0, "Luis": 0},
        )

    def test_discount_rounds_half_cent_up(self):
        # 335 * 10% = 33,5 céntimos -> se redondea a 34 -> queda 301.
        self.assertEqual(split(335, ["Ana"], discount_percent=10), {"Ana": 301})

    def test_discount_rounds_down_below_half_cent(self):
        # 334 * 10% = 33,4 céntimos -> se redondea a 33 -> queda 301.
        self.assertEqual(split(334, ["Ana"], discount_percent=10), {"Ana": 301})

    def test_zero_total_with_discount(self):
        self.assertEqual(
            split(0, ["Ana", "Luis"], discount_percent=25),
            {"Ana": 0, "Luis": 0},
        )

    def test_discount_with_single_person(self):
        self.assertEqual(split(6000, ["Ana"], discount_percent=10), {"Ana": 5400})

    def test_discounted_total_that_does_not_divide_evenly(self):
        shares = split(1000, ["Ana", "Luis", "Marta"], discount_percent=15)
        self.assertEqual(shares, {"Ana": 284, "Luis": 283, "Marta": 283})
        self.assertEqual(sum(shares.values()), 850)

    def test_shares_always_add_up_to_total(self):
        cases = (
            (1, ["Ana", "Luis", "Marta"]),
            (1000, ["Ana", "Luis", "Marta"]),
            (999, ["Ana", "Luis", "Marta"]),
            (1, ["Ana"]),
            (6000, ["Ana", "Luis", "Marta"]),
        )
        for total, people in cases:
            with self.subTest(total=total, people=people):
                shares = split(total, people)
                self.assertEqual(sum(shares.values()), total)

    def test_shares_always_add_up_to_discounted_total(self):
        cases = (
            (1000, ["Ana", "Luis", "Marta"], 15),
            (1, ["Ana", "Luis", "Marta"], 10),
            (601, ["Ana", "Luis", "Marta"], 33),
            (6000, ["Ana", "Luis"], 100),
            (335, ["Ana", "Luis", "Marta"], 7),
        )
        for total, people, discount in cases:
            with self.subTest(total=total, people=people, discount=discount):
                shares = split(total, people, discount_percent=discount)
                expected_discount = (total * discount + 50) // 100
                expected_total = total - expected_discount
                self.assertEqual(sum(shares.values()), expected_total)

    def test_one_cent_among_three_goes_to_first_person(self):
        self.assertEqual(
            split(1, ["Ana", "Luis", "Marta"]),
            {"Ana": 1, "Luis": 0, "Marta": 0},
        )

    def test_negative_discount_is_invalid(self):
        with self.assertRaises(ValueError):
            split(6000, ["Ana"], discount_percent=-1)

    def test_discount_over_100_is_invalid(self):
        with self.assertRaises(ValueError):
            split(6000, ["Ana"], discount_percent=101)

    def test_non_integer_discounts_are_invalid(self):
        for invalid in (10.0, "10", True, False):
            with self.subTest(discount=invalid):
                with self.assertRaises(ValueError):
                    split(6000, ["Ana"], discount_percent=invalid)


class FormatEurosTests(unittest.TestCase):
    def test_round_amount(self):
        self.assertEqual(format_euros(2000), "20,00 €")

    def test_cents_are_padded(self):
        self.assertEqual(format_euros(705), "7,05 €")

    def test_negative_amount(self):
        self.assertEqual(format_euros(-1250), "-12,50 €")


if __name__ == "__main__":
    unittest.main()
