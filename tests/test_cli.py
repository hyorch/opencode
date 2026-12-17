import contextlib
import io
import subprocess
import sys
import unittest
from pathlib import Path

from split_bill.cli import main
from split_bill.core import parse_amount

PROJECT_ROOT = Path(__file__).resolve().parent.parent


def run_main(argv):
    stdout = io.StringIO()
    stderr = io.StringIO()
    with contextlib.redirect_stdout(stdout), contextlib.redirect_stderr(stderr):
        code = main(argv)
    return code, stdout.getvalue(), stderr.getvalue()


def shown_total_cents(stdout):
    amounts = [line.split(": ", 1)[1] for line in stdout.splitlines()]
    return sum(parse_amount(amount) for amount in amounts)


class MainTests(unittest.TestCase):
    def test_splits_bill_in_three(self):
        code, stdout, stderr = run_main(["60", "Ana", "Luis", "Marta"])

        self.assertEqual(code, 0)
        self.assertEqual(
            stdout,
            "Ana: 20,00 €\nLuis: 20,00 €\nMarta: 20,00 €\n",
        )
        self.assertEqual(stderr, "")

    def test_accepts_decimal_amount(self):
        code, stdout, _ = run_main(["12,50", "Ana", "Luis"])

        self.assertEqual(code, 0)
        self.assertEqual(stdout, "Ana: 6,25 €\nLuis: 6,25 €\n")

    def test_without_arguments_shows_usage(self):
        code, stdout, stderr = run_main([])

        self.assertEqual(code, 2)
        self.assertEqual(stdout, "")
        self.assertIn("Uso:", stderr)

    def test_without_people_shows_usage(self):
        code, _, stderr = run_main(["60"])

        self.assertEqual(code, 2)
        self.assertIn("Uso:", stderr)

    def test_invalid_amount_is_an_error(self):
        code, stdout, stderr = run_main(["mucho", "Ana"])

        self.assertEqual(code, 2)
        self.assertEqual(stdout, "")
        self.assertIn("Error:", stderr)

    def test_discount_flag_after_people(self):
        code, stdout, stderr = run_main(["60", "Ana", "Luis", "--amigos", "10"])

        self.assertEqual(code, 0)
        self.assertEqual(stdout, "Ana: 27,00 €\nLuis: 27,00 €\n")
        self.assertEqual(stderr, "")

    def test_discount_flag_before_people(self):
        code, stdout, stderr = run_main(["60", "--amigos", "10", "Ana", "Luis"])

        self.assertEqual(code, 0)
        self.assertEqual(stdout, "Ana: 27,00 €\nLuis: 27,00 €\n")
        self.assertEqual(stderr, "")

    def test_discount_flag_before_total(self):
        code, stdout, stderr = run_main(["--amigos", "10", "60", "Ana", "Luis"])

        self.assertEqual(code, 0)
        self.assertEqual(stdout, "Ana: 27,00 €\nLuis: 27,00 €\n")
        self.assertEqual(stderr, "")

    def test_no_flag_means_no_discount(self):
        code, stdout, _ = run_main(["60", "Ana", "Luis"])

        self.assertEqual(code, 0)
        self.assertEqual(stdout, "Ana: 30,00 €\nLuis: 30,00 €\n")

    def test_discount_flag_without_value_is_an_error(self):
        code, stdout, stderr = run_main(["60", "Ana", "Luis", "--amigos"])

        self.assertEqual(code, 2)
        self.assertEqual(stdout, "")
        self.assertIn("Error:", stderr)

    def test_discount_flag_with_non_integer_value_is_an_error(self):
        code, stdout, stderr = run_main(["60", "Ana", "Luis", "--amigos", "diez"])

        self.assertEqual(code, 2)
        self.assertEqual(stdout, "")
        self.assertIn("Error:", stderr)

    def test_discount_flag_with_out_of_range_value_is_an_error(self):
        for value in ("-5", "101"):
            with self.subTest(value=value):
                code, stdout, stderr = run_main(["60", "Ana", "Luis", "--amigos", value])

                self.assertEqual(code, 2)
                self.assertEqual(stdout, "")
                self.assertIn("Error:", stderr)

    def test_zero_discount_flag_behaves_like_no_discount(self):
        code, stdout, stderr = run_main(["60", "Ana", "Luis", "--amigos", "0"])

        self.assertEqual(code, 0)
        self.assertEqual(stdout, "Ana: 30,00 €\nLuis: 30,00 €\n")
        self.assertEqual(stderr, "")

    def test_repeated_discount_flag_is_an_error(self):
        code, stdout, stderr = run_main(
            ["60", "Ana", "Luis", "--amigos", "10", "--amigos", "20"]
        )

        self.assertEqual(code, 2)
        self.assertEqual(stdout, "")
        self.assertIn("Error:", stderr)

    def test_discount_flag_with_malformed_integer_is_an_error(self):
        for value in ("1_0", "+10", " 10", "10 ", "١٠", "１０"):
            with self.subTest(value=value):
                code, stdout, stderr = run_main(["60", "Ana", "Luis", "--amigos", value])

                self.assertEqual(code, 2)
                self.assertEqual(stdout, "")
                self.assertIn("Error:", stderr)

    def test_discounted_total_that_does_not_divide_evenly(self):
        code, stdout, stderr = run_main(["10", "Ana", "Luis", "Marta", "--amigos", "15"])

        self.assertEqual(code, 0)
        self.assertEqual(
            stdout,
            "Ana: 2,84 €\nLuis: 2,83 €\nMarta: 2,83 €\n",
        )
        self.assertEqual(stderr, "")
        self.assertEqual(shown_total_cents(stdout), 850)

    def test_module_can_be_executed(self):
        result = subprocess.run(
            [sys.executable, "-m", "split_bill", "60", "Ana", "Luis", "Marta"],
            cwd=PROJECT_ROOT,
            capture_output=True,
            text=True,
            check=False,
        )

        self.assertEqual(result.returncode, 0)
        self.assertEqual(
            result.stdout,
            "Ana: 20,00 €\nLuis: 20,00 €\nMarta: 20,00 €\n",
        )

    def test_module_can_be_executed_with_discount_flag(self):
        result = subprocess.run(
            [sys.executable, "-m", "split_bill", "60", "Ana", "Luis", "--amigos", "10"],
            cwd=PROJECT_ROOT,
            capture_output=True,
            text=True,
            check=False,
        )

        self.assertEqual(result.returncode, 0)
        self.assertEqual(result.stdout, "Ana: 27,00 €\nLuis: 27,00 €\n")
        self.assertEqual(result.stderr, "")


if __name__ == "__main__":
    unittest.main()
