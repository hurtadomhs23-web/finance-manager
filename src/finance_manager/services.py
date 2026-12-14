from dataclasses import dataclass
from decimal import Decimal

from finance_manager.models import Transaction


@dataclass(frozen=True)
class TransactionTotals:
    income: Decimal
    expenses: Decimal
    balance: Decimal


def register_transaction(
    transactions: list[Transaction], kind: str, amount: Decimal, category: str
) -> Transaction:
    transaction = Transaction(kind, amount, category)
    transactions.append(transaction)
    return transaction


def get_history(transactions: list[Transaction]) -> tuple[Transaction, ...]:
    return tuple(transactions)


def calculate_totals(transactions: list[Transaction]) -> TransactionTotals:
    income_cents = 0
    expense_cents = 0
    for transaction in transactions:
        numerator, denominator = transaction.amount.as_integer_ratio()
        # The model guarantees that every amount is an exact number of cents.
        cents = numerator * 100 // denominator
        if transaction.kind == "income":
            income_cents += cents
        else:
            expense_cents += cents

    return TransactionTotals(
        income=_from_cents(income_cents),
        expenses=_from_cents(expense_cents),
        balance=_from_cents(income_cents - expense_cents),
    )


def _from_cents(cents: int) -> Decimal:
    # Construct from digits so the active decimal context cannot round the result.
    sign, digits, _ = Decimal(cents).as_tuple()
    return Decimal((sign, digits, -2))
