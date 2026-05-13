from datetime import datetime
from typing import Optional


CATEGORIES = [
    "jídlo",
    "doprava",
    "bydlení",
    "zábava",
    "zdraví",
    "oblečení",
    "vzdělání",
    "příjem",
    "ostatní",
]


class Transaction:
    """Reprezentuje jednu finanční transakci."""

    def __init__(
        self,
        amount: float,
        category: str,
        description: str,
        date: Optional[str] = None,
    ):
        """
        Inicializuje transakci.

        Args:
            amount: Částka (kladná = příjem, záporná = výdaj).
            category: Kategorie transakce.
            description: Popis transakce.
            date: Datum ve formátu YYYY-MM-DD (výchozí: dnešní datum).
        """
        self.amount = amount
        self.category = category.lower()
        self.description = description
        self.date = date or datetime.today().strftime("%Y-%m-%d")

    def is_expense(self) -> bool:
        """Vrátí True, pokud jde o výdaj."""
        return self.amount < 0

    def is_income(self) -> bool:
        """Vrátí True, pokud jde o příjem."""
        return self.amount > 0

    def to_dict(self) -> dict:
        """Převede transakci na slovník pro serializaci."""
        return {
            "amount": self.amount,
            "category": self.category,
            "description": self.description,
            "date": self.date,
        }

    @classmethod
    def from_dict(cls, data: dict) -> "Transaction":
        """Vytvoří transakci ze slovníku."""
        return cls(
            amount=data["amount"],
            category=data["category"],
            description=data["description"],
            date=data.get("date"),
        )

    def __repr__(self) -> str:
        sign = "+" if self.amount >= 0 else ""
        return (
            f"[{self.date}] {sign}{self.amount:.2f} Kč"
            f" | {self.category} | {self.description}"
        )


class FinanceTracker:
    """Správce finančních transakcí."""

    def __init__(self, transactions: Optional[list] = None):
        """
        Inicializuje tracker s volitelným seznamem transakcí.

        Args:
            transactions: Seznam objektů Transaction.
        """
        self.transactions: list[Transaction] = transactions or []

    def add_transaction(self, transaction: Transaction) -> None:
        """Přidá transakci do seznamu."""
        self.transactions.append(transaction)

    def get_balance(self) -> float:
        """Vrátí aktuální zůstatek (součet všech transakcí)."""
        return sum(t.amount for t in self.transactions)

    def get_total_income(self) -> float:
        """Vrátí celkové příjmy."""
        return sum(t.amount for t in self.transactions if t.is_income())

    def get_total_expenses(self) -> float:
        """Vrátí celkové výdaje (jako záporné číslo)."""
        return sum(t.amount for t in self.transactions if t.is_expense())

    def filter_by_category(self, category: str) -> list[Transaction]:
        """
        Vrátí transakce filtrované podle kategorie.

        Args:
            category: Název kategorie.

        Returns:
            Seznam transakcí dané kategorie.
        """
        return [t for t in self.transactions if t.category == category.lower()]

    def filter_by_month(self, year: int, month: int) -> list[Transaction]:
        """
        Vrátí transakce pro daný měsíc a rok.

        Args:
            year: Rok (např. 2024).
            month: Měsíc (1-12).

        Returns:
            Seznam transakcí z daného měsíce.
        """
        prefix = f"{year}-{month:02d}"
        return [t for t in self.transactions if t.date.startswith(prefix)]

    def get_summary_by_category(self) -> dict[str, float]:
        """
        Vrátí souhrn výdajů/příjmů seskupených podle kategorie.

        Returns:
            Slovník {kategorie: celková_částka}.
        """
        summary: dict[str, float] = {}
        for t in self.transactions:
            summary[t.category] = summary.get(t.category, 0) + t.amount
        return summary

    def get_largest_expense(self) -> Optional[Transaction]:
        """Vrátí transakci s největším výdajem."""
        expenses = [t for t in self.transactions if t.is_expense()]
        if not expenses:
            return None
        return min(expenses, key=lambda t: t.amount)
