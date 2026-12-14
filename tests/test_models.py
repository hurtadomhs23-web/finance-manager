import unittest
from dataclasses import FrozenInstanceError
from decimal import Decimal, Inexact, Rounded, localcontext

from finance_manager.models import Transaction


class TransactionTests(unittest.TestCase):
    def test_accepts_income_and_expense(self) -> None:
        for kind in ("income", "expense"):
            with self.subTest(kind=kind):
                transaction = Transaction(kind, Decimal("12.34"), "Travel")

                self.assertEqual(transaction.kind, kind)
                self.assertEqual(transaction.amount, Decimal("12.34"))
                self.assertEqual(transaction.category, "Travel")

    def test_rejects_invalid_kinds(self) -> None:
        for kind in ("", "transfer", "Income", " expense "):
            with self.subTest(kind=kind), self.assertRaises(ValueError):
                Transaction(kind, Decimal(1), "Travel")

    def test_rejects_wrong_field_types(self) -> None:
        cases = (
            (None, Decimal(1), "Travel"),
            ("income", 1, "Travel"),
            ("income", 1.0, "Travel"),
            ("income", "1.00", "Travel"),
            ("income", Decimal(1), None),
        )
        for kind, amount, category in cases:
            with (
                self.subTest(kind=kind, amount=amount, category=category),
                self.assertRaises(TypeError),
            ):
                Transaction(kind, amount, category)

    def test_rejects_nonpositive_and_nonfinite_amounts(self) -> None:
        for value in ("0", "-0.00", "-1.25", "NaN", "sNaN", "Infinity", "-Infinity"):
            with self.subTest(value=value), self.assertRaises(ValueError):
                Transaction("income", Decimal(value), "Travel")

    def test_accepts_amounts_exactly_representable_in_cents(self) -> None:
        for value in ("1", "1.2", "0.01", "1.2300", "0.0100", "1.000", "1E+1000"):
            with self.subTest(value=value):
                amount = Decimal(value)
                transaction = Transaction("income", amount, "Travel")

                self.assertEqual(transaction.amount.as_tuple(), amount.as_tuple())

    def test_rejects_amounts_with_nonzero_digits_beyond_cents(self) -> None:
        for value in ("1.234", "1.2301", "0.00100", "0.00999", "1E-1000000"):
            with self.subTest(value=value), self.assertRaises(ValueError):
                Transaction("income", Decimal(value), "Travel")

    def test_precision_validation_does_not_round_under_decimal_context(self) -> None:
        with localcontext() as context:
            context.prec = 2
            context.traps[Inexact] = True
            context.traps[Rounded] = True

            amount = Decimal("123.4500")
            transaction = Transaction("income", amount, "Travel")
            self.assertEqual(transaction.amount.as_tuple(), amount.as_tuple())

            with self.assertRaises(ValueError):
                Transaction("income", Decimal("123.4501"), "Travel")

    def test_rejects_blank_categories(self) -> None:
        for category in ("", "   ", "\t\n"):
            with self.subTest(category=category), self.assertRaises(ValueError):
                Transaction("expense", Decimal(1), category)

    def test_trims_category_without_changing_case_or_internal_spaces(self) -> None:
        transaction = Transaction("expense", Decimal(1), " \tViajes  Locales\n")

        self.assertEqual(transaction.category, "Viajes  Locales")

    def test_cannot_reassign_fields(self) -> None:
        transaction = Transaction("income", Decimal(1), "Travel")

        for field, value in (
            ("kind", "expense"),
            ("amount", Decimal(2)),
            ("category", "Food"),
        ):
            with self.subTest(field=field), self.assertRaises(FrozenInstanceError):
                setattr(transaction, field, value)
