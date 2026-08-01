from fastapi import APIRouter, HTTPException, Query
from typing import List, Optional
from datetime import datetime
from uuid import uuid4

from .models import Expense, ExpenseCreate
from .storage import (
    add_expense,
    delete_expense as storage_delete_expense,
    get_all_expenses,
    get_expenses_by_category,
    calculate_total,
)

router = APIRouter()


@router.get("/expenses", response_model=List[Expense], tags=["Expenses"])
def get_expenses(category: Optional[str] = Query(None, description="Filter by category (case-insensitive)")):
    """Return all expenses, optionally filtered by category."""
    if category:
        return get_expenses_by_category(category)
    return get_all_expenses()


@router.get("/expenses/total", tags=["Expenses"])
def get_expenses_total(category: Optional[str] = Query(None, description="Filter total by category (case-insensitive)")):
    """Return the total amount of expenses.
    
    Optionally filter the total by a specific category.
    """
    total = calculate_total(category)
    return {"total": total}


@router.post("/expenses", response_model=Expense, status_code=201, tags=["Expenses"])
def create_expense(expense_create: ExpenseCreate):
    """Create a new expense and persist it to local storage.
    
    The `id` is generated automatically on the server using uuid4.
    The client must not provide an `id` in the request body.
    """
    expense = Expense(
        id=str(uuid4()),
        **expense_create.model_dump()
    )
    add_expense(expense)
    return expense


@router.delete("/expenses/{expense_id}", tags=["Expenses"])
def delete_expense(expense_id: str):
    """Delete an expense by its ID.
    
    Returns 404 if the expense does not exist.
    """
    deleted = storage_delete_expense(expense_id)
    if not deleted:
        raise HTTPException(status_code=404, detail="Expense not found")
    return {"message": "Expense deleted successfully"}


@router.get("/expenses/monthly-summary", tags=["Expenses"])
def get_monthly_summary(month: str = Query(..., description="Month in YYYY-MM format")):
    """Return a monthly summary of expenses.
    
    The response includes the total amount, expense count,
    and the list of expenses for the specified month.
    """
    try:
        datetime.strptime(month, "%Y-%m")
    except ValueError:
        raise HTTPException(status_code=400, detail="Invalid month format. Use YYYY-MM.")
    
    expenses = get_all_expenses()
    filtered = [e for e in expenses if str(e.get("date", "")).startswith(month)]
    
    total = sum(float(e.get("amount", 0.0)) for e in filtered)
    
    return {
        "month": month,
        "total": total,
        "count": len(filtered),
        "expenses": filtered,
    }
