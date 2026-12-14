import unittest
from dataclasses import FrozenInstanceError
from decimal import Decimal, Inexact, Overflow, Rounded, localcontext

from finance_manager.models import Transaction
from finance_manager.services import (
    TransactionTotals,
    calculate_totals,
    get_history,
    register_transaction,
)


class TransactionServiceTests(unittest.TestCase):
    def test_register_returns_the_transaction_it_appends(self) -> None:
        existing = Transaction("income", Decimal(10), "Work")
        transactions = [existing]
        amount = Decimal("0.0100")

        registered = register_transaction(transactions, "expense", amount, " Food ")

        self.assertEqual(transactions, [existing, registered])
        self.assertIs(transactions[-1], registered)
        self.assertEqual(registered.kind, "expense")
        self.assertEqual(registered.amount.as_tuple(), amount.as_tuple())
        self.assertEqual(registered.category, "Food")

    def test_invalid_registration_leaves_transactions_intact(self) -> None:
        existing = Transaction("income", Decimal(10), "Work")
        transactions = [existing]

        with self.assertRaises(ValueError):
            register_transaction(transactions, "expense", Decimal("0.001"), "Food")
        self.assertEqual(transactions, [existing])

        with self.assertRaises(TypeError):
            register_transaction(transactions, "expense", 1, "Food")
        self.assertEqual(transactions, [existing])

    def test_empty_history(self) -> None:
        self.assertEqual(get_history([]), ())

    def test_history_is_an_ordered_snapshot(self) -> None:
        first = Transaction("expense", Decimal(2), "Food")
        second = Transaction("income", Decimal(10), "Work")
        transactions = [first, second]

        history = get_history(transactions)
        third = register_transaction(transactions, "expense", Decimal(3), "Travel")

        self.assertEqual(history, (first, second))
        self.assertEqual(get_history(transactions), (first, second, third))

    def test_empty_totals_are_zero(self) -> None:
        zero = Decimal(0)

        self.assertEqual(calculate_totals([]), TransactionTotals(zero, zero, zero))

    def test_exact_sum_and_cent_carry_for_income_only(self) -> None:
        cases = (
            ("0.1000", "0.20", "0.30"),
            ("99.99", "0.01", "100.00"),
        )
        for first, second, expected in cases:
            with self.subTest(first=first, second=second):
                transactions = [
                    Transaction("income", Decimal(first), "Work"),
                    Transaction("income", Decimal(second), "Work"),
                ]
                income = Decimal(expected)

                self.assertEqual(
                    calculate_totals(transactions),
                    TransactionTotals(income, Decimal(0), income),
                )

    def test_expenses_without_income_produce_a_negative_balance(self) -> None:
        transactions = [Transaction("expense", Decimal("0.500"), "Food")]

        self.assertEqual(
            calculate_totals(transactions),
            TransactionTotals(Decimal(0), Decimal("0.50"), Decimal("-0.50")),
        )

    def test_totals_are_immutable(self) -> None:
        totals = calculate_totals([])

        with self.assertRaises(FrozenInstanceError):
            totals.balance = Decimal(1)

    def test_cent_survives_cancellation_in_either_order(self) -> None:
        transactions = [
            Transaction("income", Decimal("1E+30"), "Work"),
            Transaction("income", Decimal("0.0100"), "Work"),
            Transaction("expense", Decimal("1E+30"), "Travel"),
        ]
        expected = TransactionTotals(
            Decimal("1000000000000000000000000000000.01"),
            Decimal("1E+30"),
            Decimal("0.01"),
        )

        self.assertEqual(calculate_totals(transactions), expected)
        self.assertEqual(calculate_totals(transactions[::-1]), expected)

    def test_totals_are_exact_under_a_restrictive_decimal_context(self) -> None:
        large_amount = Decimal("1E+5000")
        transactions = [
            Transaction("income", large_amount, "Work"),
            Transaction("expense", large_amount, "Travel"),
            Transaction("expense", Decimal("0.0100"), "Food"),
        ]
        expected_expenses = Decimal("1" + "0" * 5000 + ".01")

        with localcontext() as context:
            context.prec = 2
            context.Emax = 9
            context.traps[Inexact] = True
            context.traps[Overflow] = True
            context.traps[Rounded] = True

            self.assertEqual(
                calculate_totals(transactions),
                TransactionTotals(large_amount, expected_expenses, Decimal("-0.01")),
            )
