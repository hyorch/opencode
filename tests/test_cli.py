import contextlib
import io
import subprocess
import sys
import unittest
from pathlib import Path

from split_bill.cli import main

PROJECT_ROOT = Path(__file__).resolve().parent.parent


def run_main(argv):
    stdout = io.StringIO()
    stderr = io.StringIO()
    with contextlib.redirect_stdout(stdout), contextlib.redirect_stderr(stderr):
        code = main(argv)
    return code, stdout.getvalue(), stderr.getvalue()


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


if __name__ == "__main__":
    unittest.main()
