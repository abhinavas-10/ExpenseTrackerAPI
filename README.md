# Smart Expense Tracker API

A simple and lightweight REST API built with **FastAPI** for managing personal expenses. The application stores data in a local JSON file, making it easy to run without setting up a database.

## Features

* **Add Expenses:** Record new expenses with built-in validation for titles, amounts, categories, and dates.
* **View Expenses:** Retrieve all saved expenses in a single request.
* **Filter by Category:** Easily find expenses that belong to a specific category.
* **Calculate Totals:** View the total amount spent or calculate totals for a particular category.
* **Delete Expenses:** Remove expenses safely using their unique UUID.
* **Input Validation:** Prevent invalid data such as empty titles, negative amounts, invalid dates, or missing categories.

---

## Tech Stack

* **Language:** Python 3.11+
* **Framework:** FastAPI
* **Data Validation:** Pydantic
* **Testing:** Pytest & FastAPI TestClient
* **Server:** Uvicorn
* **Storage:** JSON (`expenses.json`)

---

## Getting Started

### 1. Clone the Repository

```bash
git clone https://github.com/abhinavas-10/ExpenseTrackerAPI.git
cd ExpenseTrackerAPI
```

### 2. Create a Virtual Environment

```bash
python -m venv venv
```

Activate the virtual environment:

**Windows**

```bash
venv\Scripts\activate
```

**macOS / Linux**

```bash
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the Application

```bash
uvicorn src.main:app --reload
```

The API will be available at:

* API: `http://127.0.0.1:8000`
* Swagger UI: `http://127.0.0.1:8000/docs`
* ReDoc: `http://127.0.0.1:8000/redoc`

---

## Running Tests

Run the complete test suite using:

```bash
pytest
```

or

```bash
pytest -v
```

---

## Project Structure

```text
ExpenseTrackerAPI/
│
├── README.md
├── AI_NOTES.md
├── requirements.txt
├── .gitignore
├── src/
│   ├── __init__.py
│   ├── main.py
│   ├── models.py
│   ├── routes.py
│   ├── storage.py
│   ├── utils.py
│   └── expenses.json
│
└── tests/
    └── test_api.py

## API Endpoints

| Method | Endpoint                 | Description                                 |
| ------ | ------------------------ | ------------------------------------------- |
| POST   | `/expenses`              | Create a new expense                        |
| GET    | `/expenses`              | Retrieve all expenses or filter by category |
| GET    | `/expenses/total`        | Calculate total expenses                    |
| DELETE | `/expenses/{expense_id}` | Delete an expense by UUID                   |

---
## Test Results

The application has been tested using Pytest.

The test suite covers:

- Expense creation
- Expense retrieval
- Category filtering
- Total calculation
- Expense deletion
- UUID validation
- Input validation
- Edge cases
## License

This project was developed as a FastAPI learning project and take-home assignment to demonstrate REST API design, validation, testing, and clean project organization.
