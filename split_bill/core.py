"""Lógica de la aplicación: importes en céntimos y reparto de la cuenta."""

from collections.abc import Iterable


def parse_amount(text: str) -> int:
    """Convierte un importe como "12,50" o "12,5" en céntimos.

    Lanza ValueError si el texto no es un importe válido.
    """
    value = text.strip().replace(" ", "")
    if value.endswith("€"):
        value = value[:-1].strip()

    if not value:
        raise ValueError(f"Importe no válido: {text!r}")
    if value.count(",") > 1:
        raise ValueError(f"Importe no válido: {text!r}")

    whole, separator, fraction = value.partition(",")
    if separator and len(fraction) > 2:
        raise ValueError(f"Importe no válido: {text!r}")

    whole = whole or "0"
    fraction = fraction.ljust(2, "0") if separator else "00"
    if not whole.isdigit() or not fraction.isdigit():
        raise ValueError(f"Importe no válido: {text!r}")

    return int(whole) * 100 + int(fraction)


def split(total: int, people: Iterable[str]) -> dict[str, int]:
    """Reparte el total a partes iguales y devuelve lo que paga cada persona."""
    names = list(people)
    if not names:
        raise ValueError("Hace falta al menos una persona")
    if total < 0:
        raise ValueError("El total no puede ser negativo")
    if len(set(names)) != len(names):
        raise ValueError("Hay nombres repetidos")

    share = total // len(names)
    return {name: share for name in names}


def format_euros(cents: int) -> str:
    """Devuelve los céntimos con formato "12,50 €"."""
    sign = "-" if cents < 0 else ""
    euros, rest = divmod(abs(cents), 100)
    return f"{sign}{euros},{rest:02d} €"
