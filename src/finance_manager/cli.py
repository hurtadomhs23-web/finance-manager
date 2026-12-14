from __future__ import annotations

import re
from collections.abc import Callable
from contextlib import suppress
from decimal import Decimal, InvalidOperation
from typing import TYPE_CHECKING

from finance_manager.services import calculate_totals, get_history, register_transaction

if TYPE_CHECKING:
    from finance_manager.models import Transaction


MENU = """\
Finance Manager
1. Registrar ingreso
2. Registrar gasto
3. Consultar historial
4. Consultar saldo
5. Resumen financiero
6. Salir"""

AMOUNT_PATTERN = re.compile(r"[0-9]+(?:\.[0-9]+)?")


def run(read: Callable[[str], str], write: Callable[[str], None]) -> int:
    try:
        with suppress(EOFError):
            run_menu(read, write)
        write("\nSesión finalizada.")
    except KeyboardInterrupt:
        with suppress(KeyboardInterrupt):
            write("\nSesión interrumpida.")
        return 130
    return 0


def run_menu(read: Callable[[str], str], write: Callable[[str], None]) -> None:
    transactions: list[Transaction] = []
    while True:
        write(MENU)
        match read("Elige una opción: ").strip():
            case "1":
                prompt_transaction(transactions, "income", read, write)
            case "2":
                prompt_transaction(transactions, "expense", read, write)
            case "3":
                show_history(transactions, write)
            case "4":
                balance = calculate_totals(transactions).balance
                write(f"Saldo: {format_amount(balance)}")
            case "5":
                show_summary(transactions, write)
            case "6":
                return
            case _:
                write("Opción inválida. Elige un número del 1 al 6.")


def prompt_transaction(
    transactions: list[Transaction],
    kind: str,
    read: Callable[[str], str],
    write: Callable[[str], None],
) -> None:
    amount_text = read("Importe en S/. (o escribe cancelar): ").strip()
    if amount_text == "cancelar":
        write("Registro cancelado.")
        return
    if AMOUNT_PATTERN.fullmatch(amount_text) is None:
        write("Importe inválido. Escribe un número como 12 o 12.34.")
        return
    try:
        amount = Decimal(amount_text)
    except InvalidOperation:
        write("Importe inválido. No se pudo interpretar el número.")
        return

    category = read("Categoría: ")
    try:
        register_transaction(transactions, kind, amount, category)
    except ValueError:
        write(
            "Movimiento rechazado. El importe debe ser mayor que cero y exacto "
            "en céntimos. La categoría debe contener texto."
        )
        return
    write("Movimiento registrado.")


def show_history(transactions: list[Transaction], write: Callable[[str], None]) -> None:
    history = get_history(transactions)
    if not history:
        write("El historial está vacío.")
        return
    write("Historial de movimientos")
    for transaction in history:
        kind = "Ingreso" if transaction.kind == "income" else "Gasto"
        amount = format_amount(transaction.amount)
        write(f"{kind} | {amount} | {transaction.category}")


def show_summary(transactions: list[Transaction], write: Callable[[str], None]) -> None:
    totals = calculate_totals(transactions)
    write("Resumen financiero")
    write(f"Ingresos: {format_amount(totals.income)}")
    write(f"Gastos: {format_amount(totals.expenses)}")
    write(f"Saldo: {format_amount(totals.balance)}")


def format_amount(amount: Decimal) -> str:
    return f"S/. {amount:.2f}"
