"""Interfaz de línea de comandos."""

import sys

from .core import format_euros, parse_amount, split

USAGE = (
    "Uso: python -m split_bill <total> <persona> [<persona> ...] "
    "[--amigos <porcentaje>]"
)
AMIGOS_FLAG = "--amigos"


def _parse_discount(text: str) -> int:
    """Convierte el porcentaje de descuento en un entero."""
    if not text.isascii() or not text.isdigit():
        raise ValueError(f"Descuento no válido: {text!r}")
    return int(text)


def _parse_args(args: list[str]) -> tuple[str | None, list[str], int]:
    """Separa el total, las personas y el descuento de los argumentos."""
    total_text: str | None = None
    people: list[str] = []
    discount_percent = 0
    discount_seen = False

    index = 0
    while index < len(args):
        arg = args[index]
        if arg == AMIGOS_FLAG:
            if discount_seen:
                raise ValueError(f"Indica {AMIGOS_FLAG} una sola vez")
            discount_seen = True
            if index + 1 >= len(args):
                raise ValueError(f"Falta el porcentaje después de {AMIGOS_FLAG}")
            discount_percent = _parse_discount(args[index + 1])
            index += 2
            continue
        if total_text is None:
            total_text = arg
        else:
            people.append(arg)
        index += 1

    return total_text, people, discount_percent


def main(argv: list[str] | None = None) -> int:
    """Ejecuta la aplicación y devuelve el código de salida."""
    args = list(sys.argv[1:] if argv is None else argv)

    try:
        total_text, people, discount_percent = _parse_args(args)
    except ValueError as error:
        print(f"Error: {error}", file=sys.stderr)
        return 2

    if total_text is None or not people:
        print(USAGE, file=sys.stderr)
        return 2

    try:
        total = parse_amount(total_text)
        shares = split(total, people, discount_percent)
    except ValueError as error:
        print(f"Error: {error}", file=sys.stderr)
        return 2

    for name, amount in shares.items():
        print(f"{name}: {format_euros(amount)}")
    return 0
