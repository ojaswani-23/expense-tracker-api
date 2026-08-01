# Smart Expense Tracker API

A REST API for tracking expenses efficiently, built with FastAPI. Expenses are persisted in a local JSON file — no database required, 

# Features

- Add Expense — Create a new expense.
- View All Expenses —  Retrieve the full list of recorded expenses.
- Filter by Category — Filter expenses by category (case-insensitive).
- Calculate Total Expenses — Get the sum of all expenses, optionally filtered by category.
- Delete Expense — Remove an expense by its ID.
- Monthly Summary(Bonus)  — Get a summary for a specific month.   

# Tech Stack

- FastAPI — Web framework for building the REST API
- Pydantic v2 — Data validation and serialization
- Uvicorn — ASGI server for running the application
- JSON file storage — Local `data.json` for storing expenses
- pytest — Testing framework

# Project Structure

expense-tracker-api/
├── src/
│   ├── main.py      
│   ├── models.py        
│   ├── routes.py       
│   ├── storage.py       
│   ├── data.json       
│   └── __init__.py
├── tests/
│   └── test_api.py      
├── requirements.txt
├── README.md
├── AI_NOTES.md
└── .gitignore


# Installation

1. Clone the repository and navigate to the project directory.

2. Install dependencies:

 run the command -    pip install -r requirements.txt

# Running the Server

command:
uvicorn src.main:app --reload

The server starts on `http://127.0.0.1:8000` by default.

# Running Tests

To run the test -  pytest


# API Endpoints

| Method | Endpoint                     | Description                                      |
|--------|------------------------------|--------------------------------------------------|
| GET    | `/`                          | Health check                                     |
| GET    | `/expenses`                  | Get all expenses (optionally filter by category) |
| GET    | `/expenses/total`            | Calculate total expenses (optionally by category)|
| GET    | `/expenses/monthly-summary`  | Get monthly summary for a given month            |
| POST   | `/expenses`                  | Create a new expense                             |
| DELETE | `/expenses/{expense_id}`     | Delete an expense by ID                          |


# Create Expense

**POST** `/expenses`

**Request body:**

```json
{
  "title": "Groceries",
  "amount": 50.0,
  "category": "food",
  "date": "2026-07-31"
}
```

**Response (201):**

```json
{
  "id": "a1b2c3d4-e5f6-7890-abcd-ef1234567890",
  "title": "Groceries",
  "amount": 50.0,
  "category": "food",
  "date": "2026-07-31"
}
```

# Get All Expenses (with optional category filter)

**GET** `/expenses`

**Query parameter:** `category` (optional) — filter by category, case-insensitive.

**Response (200):**

```json
[
  {
    "id": "a1b2c3d4-e5f6-7890-abcd-ef1234567890",
    "title": "Groceries",
    "amount": 50.0,
    "category": "food",
    "date": "2026-07-31"
  }
]
```

# Get Total Expenses

**GET** `/expenses/total`

**Query parameter:** `category` (optional) — filter total by category, case-insensitive.

**Response (200):**

```json
{
  "total": 150.0
}
```

# Get Monthly Summary

**GET** `/expenses/monthly-summary?month=2026-07`

**Query parameter:** `month` (required) — month in `YYYY-MM` format.

**Response (200):**

```json
{
  "month": "2026-07",
  "total": 1030.0,
  "count": 3,
  "expenses": [
    {
      "id": "a1b2c3d4-e5f6-7890-abcd-ef1234567890",
      "title": "Groceries",
      "amount": 50.0,
      "category": "food",
      "date": "2026-07-31"
    }
  ]
}
```

# Delete Expense

**DELETE** `/expenses/{expense_id}`

**Response (200):**

```json
{
  "message": "Expense deleted successfully"
}
```

**Response (404):**

```json
{
  "detail": "Expense not found"
}
```

# Swagger Documentation

Interactive API documentation is available at:

- **Swagger UI:** [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs)

Swagger UI provides interactive API documentation where you can:
- View all available endpoints.
- Send API requests directly from the browser.
- Test request and response payloads without using external tools.

# Assumptions

- Expenses are stored in a local `src/data.json` file. The file is created automatically if it does not exist.
- Expense IDs are unique UUIDs generated automatically.
- Category filtering is case-insensitive.
- The `date` field uses the `YYYY-MM-DD` format (ISO 8601 date).
- No authentication or authorization is implemented — the API is open to all callers.

