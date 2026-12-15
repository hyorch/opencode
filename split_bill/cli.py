"""Interfaz de línea de comandos."""

import sys

from .core import format_euros, parse_amount, split

USAGE = "Uso: python -m split_bill <total> <persona> [<persona> ...]"


def main(argv: list[str] | None = None) -> int:
    """Ejecuta la aplicación y devuelve el código de salida."""
    args = list(sys.argv[1:] if argv is None else argv)
    if len(args) < 2:
        print(USAGE, file=sys.stderr)
        return 2

    try:
        total = parse_amount(args[0])
        shares = split(total, args[1:])
    except ValueError as error:
        print(f"Error: {error}", file=sys.stderr)
        return 2

    for name, amount in shares.items():
        print(f"{name}: {format_euros(amount)}")
    return 0
