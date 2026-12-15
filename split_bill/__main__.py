"""Punto de entrada para `python -m split_bill`."""

import sys

from .cli import main

if __name__ == "__main__":
    sys.exit(main())
