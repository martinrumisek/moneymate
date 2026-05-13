import json
import os
from typing import Optional

from tracker import FinanceTracker, Transaction

DEFAULT_FILE = "data.json"


def save_data(tracker: FinanceTracker, filepath: str = DEFAULT_FILE) -> None:
 
    data = [t.to_dict() for t in tracker.transactions]
    with open(filepath, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)


def load_data(filepath: str = DEFAULT_FILE) -> FinanceTracker:

    if not os.path.exists(filepath):
        return FinanceTracker()
    with open(filepath, "r", encoding="utf-8") as f:
        data = json.load(f)
    transactions = [Transaction.from_dict(item) for item in data]
    return FinanceTracker(transactions)


def delete_data(filepath: str = DEFAULT_FILE) -> bool:

    if os.path.exists(filepath):
        os.remove(filepath)
        return True
    return False
