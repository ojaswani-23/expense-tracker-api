import json
from pathlib import Path
from typing import List, Optional

from .models import Expense


DATA_FILE = Path(__file__).parent / "data.json"


def load_expenses() -> List[dict]:
    """Read expenses from the local JSON file.
    
    Returns an empty list if the file does not exist,
    is empty, or contains invalid JSON.
    """
    if not DATA_FILE.exists():
        return []
    
    try:
        data = DATA_FILE.read_text(encoding="utf-8").strip()
        if not data:
            return []
        return json.loads(data)
    except (json.JSONDecodeError, OSError):
        return []


def save_expenses(expenses: List[dict]) -> None:
    """Write the list of expenses to the local JSON file.
    
    The JSON is written with indentation for readability.
    """
    DATA_FILE.write_text(
        json.dumps(expenses, indent=2, default=str),
        encoding="utf-8"
    )


def add_expense(expense: Expense) -> None:
    """Append a new expense to the JSON file."""
    expenses = load_expenses()
    expenses.append(expense.model_dump(mode="json"))
    save_expenses(expenses)


def delete_expense(expense_id: str) -> bool:
    """Delete an expense by its ID.
    
    Returns True if the expense was found and removed,
    otherwise returns False.
    """
    expenses = load_expenses()
    filtered = [e for e in expenses if e.get("id") != expense_id]
    
    if len(filtered) == len(expenses):
        return False
    
    save_expenses(filtered)
    return True


def get_all_expenses() -> List[dict]:
    """Return all expenses from the JSON file."""
    return load_expenses()


def get_expenses_by_category(category: str) -> List[dict]:
    """Return expenses that match the given category (case-insensitive)."""
    if not category:
        return []
    
    lower_category = category.lower()
    return [
        expense for expense in load_expenses()
        if expense.get("category", "").lower() == lower_category
    ]


def calculate_total(category: Optional[str] = None) -> float:
    """Calculate the total amount of expenses.
    
    If a category is provided, only expenses matching that
    category (case-insensitive) are included in the total.
    """
    expenses = (
        get_expenses_by_category(category)
        if category
        else load_expenses()
    )
    
    return sum(float(expense.get("amount", 0.0)) for expense in expenses)
