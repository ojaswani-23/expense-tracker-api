from fastapi.testclient import TestClient
import sys
import os
import json

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from src.main import app

client = TestClient(app)


def _data_path():
    return os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "src", "data.json")


def _load_data():
    with open(_data_path(), "r", encoding="utf-8") as f:
        return json.load(f)


def _save_data(data):
    with open(_data_path(), "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2)


def test_health_check():
    response = client.get("/")
    assert response.status_code == 200
    assert response.json()["status"] == "healthy"

def test_get_expenses():
    response = client.get("/expenses")
    assert response.status_code == 200

def test_create_expense():
    expense_data = {
        "title": "Test Expense",
        "amount": 100.0,
        "category": "Food",
        "date": "2026-08-31"
    }
    response = client.post("/expenses", json=expense_data)
    assert response.status_code == 201


def test_monthly_summary_valid_month():
    original = _load_data()
    _save_data([])
    
    try:
        expense_data = {
            "title": "Groceries",
            "amount": 250.0,
            "category": "Food",
            "date": "2026-07-15"
        }
        client.post("/expenses", json=expense_data)
        
        response = client.get("/expenses/monthly-summary?month=2026-07")
        assert response.status_code == 200
        data = response.json()
        assert data["month"] == "2026-07"
        assert data["total"] == 250.0
        assert data["count"] == 1
        assert len(data["expenses"]) == 1
    finally:
        _save_data(original)


def test_monthly_summary_no_expenses():
    response = client.get("/expenses/monthly-summary?month=2099-01")
    assert response.status_code == 200
    data = response.json()
    assert data["month"] == "2099-01"
    assert data["total"] == 0
    assert data["count"] == 0
    assert data["expenses"] == []


def test_monthly_summary_invalid_month():
    response = client.get("/expenses/monthly-summary?month=invalid")
    assert response.status_code == 400
    assert "Invalid month format" in response.json()["detail"]
