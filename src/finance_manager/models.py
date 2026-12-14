from dataclasses import dataclass
from decimal import Decimal


@dataclass(frozen=True)
class Transaction:
    kind: str
    amount: Decimal
    category: str

    def __post_init__(self) -> None:
        if not isinstance(self.kind, str):
            raise TypeError("kind must be a string")
        if self.kind not in ("income", "expense"):
            raise ValueError("kind must be 'income' or 'expense'")

        if not isinstance(self.amount, Decimal):
            raise TypeError("amount must be a Decimal")
        if not self.amount.is_finite() or self.amount <= 0:
            raise ValueError("amount must be finite and greater than zero")

        _, digits, exponent = self.amount.as_tuple()
        # Only digits beyond the hundredths place must be zero.
        if isinstance(exponent, int) and exponent < -2 and any(digits[exponent + 2 :]):
            raise ValueError("amount must have at most two effective decimal places")

        if not isinstance(self.category, str):
            raise TypeError("category must be a string")
        category = self.category.strip()
        if not category:
            raise ValueError("category must not be blank")
        object.__setattr__(self, "category", category)
