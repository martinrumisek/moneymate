import os
import pytest
from tracker import Transaction, FinanceTracker, CATEGORIES
from storage import save_data, load_data, delete_data


# Transaction testy


class TestTransaction:
    def test_expense_is_negative(self):
        t = Transaction(-500, "jídlo", "Oběd")
        assert t.is_expense() is True
        assert t.is_income() is False

    def test_income_is_positive(self):
        t = Transaction(10000, "příjem", "Výplata")
        assert t.is_income() is True
        assert t.is_expense() is False

    def test_default_date_is_today(self):
        from datetime import datetime
        t = Transaction(100, "ostatní", "Test")
        assert t.date == datetime.today().strftime("%Y-%m-%d")

    def test_custom_date(self):
        t = Transaction(-200, "zábava", "Kino", date="2024-03-15")
        assert t.date == "2024-03-15"

    def test_to_dict_and_from_dict(self):
        t = Transaction(-300, "doprava", "Bus", date="2024-01-10")
        d = t.to_dict()
        t2 = Transaction.from_dict(d)
        assert t2.amount == t.amount
        assert t2.category == t.category
        assert t2.description == t.description
        assert t2.date == t.date

    def test_repr_contains_amount(self):
        t = Transaction(-150.5, "jídlo", "Pizza")
        assert "-150.50" in repr(t)


# FinanceTracker testy


class TestFinanceTracker:
    def setup_method(self):
        """Připraví tracker s několika transakcemi pro každý test."""
        self.tracker = FinanceTracker()
        self.tracker.add_transaction(Transaction(10000, "příjem", "Výplata"))
        self.tracker.add_transaction(Transaction(-500, "jídlo", "Supermarket"))
        self.tracker.add_transaction(Transaction(-200, "doprava", "MHD"))
        self.tracker.add_transaction(Transaction(-1500, "bydlení", "Nájem"))

    def test_balance(self):
        assert self.tracker.get_balance() == pytest.approx(7800.0)

    def test_total_income(self):
        assert self.tracker.get_total_income() == pytest.approx(10000.0)

    def test_total_expenses(self):
        assert self.tracker.get_total_expenses() == pytest.approx(-2200.0)

    def test_filter_by_category(self):
        results = self.tracker.filter_by_category("jídlo")
        assert len(results) == 1
        assert results[0].description == "Supermarket"

    def test_filter_by_category_case_insensitive(self):
        results = self.tracker.filter_by_category("JÍDLO")
        assert len(results) == 1

    def test_filter_by_month(self):
        from datetime import datetime
        year = int(datetime.today().strftime("%Y"))
        month = int(datetime.today().strftime("%m"))
        results = self.tracker.filter_by_month(year, month)
        assert len(results) == 4  # všechny jsou z dnešního měsíce

    def test_filter_by_month_no_results(self):
        results = self.tracker.filter_by_month(1900, 1)
        assert results == []

    def test_summary_by_category(self):
        summary = self.tracker.get_summary_by_category()
        assert "jídlo" in summary
        assert summary["jídlo"] == pytest.approx(-500.0)

    def test_largest_expense(self):
        biggest = self.tracker.get_largest_expense()
        assert biggest is not None
        assert biggest.amount == pytest.approx(-1500.0)

    def test_largest_expense_no_expenses(self):
        tracker = FinanceTracker()
        tracker.add_transaction(Transaction(500, "příjem", "Brigáda"))
        assert tracker.get_largest_expense() is None

    def test_empty_tracker_balance(self):
        tracker = FinanceTracker()
        assert tracker.get_balance() == 0.0

# Storage testy

class TestStorage:
    TEST_FILE = "test_data.json"

    def teardown_method(self):
        """Smaže testovací soubor po každém testu."""
        if os.path.exists(self.TEST_FILE):
            os.remove(self.TEST_FILE)

    def test_save_and_load(self):
        tracker = FinanceTracker()
        tracker.add_transaction(Transaction(500, "příjem", "Test"))
        save_data(tracker, self.TEST_FILE)

        loaded = load_data(self.TEST_FILE)
        assert len(loaded.transactions) == 1
        assert loaded.transactions[0].amount == 500

    def test_load_nonexistent_file(self):
        tracker = load_data("neexistujici.json")
        assert len(tracker.transactions) == 0

    def test_delete_data(self):
        tracker = FinanceTracker()
        save_data(tracker, self.TEST_FILE)
        result = delete_data(self.TEST_FILE)
        assert result is True
        assert not os.path.exists(self.TEST_FILE)

    def test_delete_nonexistent(self):
        result = delete_data("neexistujici.json")
        assert result is False


# ---------------------------------------------------------------------------
# Ostatní testy
# ---------------------------------------------------------------------------

def test_categories_not_empty():
    assert len(CATEGORIES) > 0

def test_categories_contains_prijem():
    assert "příjem" in CATEGORIES
