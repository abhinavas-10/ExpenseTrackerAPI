from datetime import date
from pathlib import Path

import pytest
from fastapi.testclient import TestClient

from src.main import app

BASE_URL = "/expenses"
TODAY = date.today().isoformat()
DATA_FILE = Path("src") / "expenses.json"


@pytest.fixture
def client():
    """
    Create a new TestClient instance for each test.
    """
    return TestClient(app)


@pytest.fixture(autouse=True)
def clear_expenses():
    """
    Reset the JSON file before every test.
    """
    DATA_FILE.write_text("[]", encoding="utf-8")
    yield
    DATA_FILE.write_text("[]", encoding="utf-8")


def create_sample_expense(
    client,
    title="Lunch",
    amount=250,
    category="Food",
    expense_date=TODAY,
):
    return client.post(
        BASE_URL,
        json={
            "title": title,
            "amount": amount,
            "category": category,
            "date": expense_date,
        },
    )


# =====================================================
# CREATE EXPENSE TESTS
# =====================================================

def test_create_expense(client):
    response = create_sample_expense(client)

    assert response.status_code == 201

    data = response.json()

    assert "id" in data
    assert data["title"] == "Lunch"
    assert data["amount"] == 250
    assert data["category"] == "Food"


def test_float_amount(client):
    response = create_sample_expense(
        client,
        amount=200.75,
    )

    assert response.status_code == 201
    assert response.json()["amount"] == 200.75


def test_large_amount(client):
    response = create_sample_expense(
        client,
        amount=100000000,
    )

    assert response.status_code == 201
    assert response.json()["amount"] == 100000000


# =====================================================
# VALIDATION TESTS
# =====================================================

def test_invalid_negative_amount(client):
    response = client.post(
        BASE_URL,
        json={
            "title": "Lunch",
            "amount": -50,
            "category": "Food",
            "date": TODAY,
        },
    )

    assert response.status_code == 422


def test_empty_title(client):
    response = client.post(
        BASE_URL,
        json={
            "title": "",
            "amount": 100,
            "category": "Food",
            "date": TODAY,
        },
    )

    assert response.status_code == 422


def test_whitespace_title(client):
    response = client.post(
        BASE_URL,
        json={
            "title": "      ",
            "amount": 100,
            "category": "Food",
            "date": TODAY,
        },
    )

    assert response.status_code == 422


def test_empty_category(client):
    response = client.post(
        BASE_URL,
        json={
            "title": "Lunch",
            "amount": 100,
            "category": "",
            "date": TODAY,
        },
    )

    assert response.status_code == 422


def test_whitespace_category(client):
    response = client.post(
        BASE_URL,
        json={
            "title": "Lunch",
            "amount": 100,
            "category": "      ",
            "date": TODAY,
        },
    )

    assert response.status_code == 422


def test_invalid_date(client):
    response = client.post(
        BASE_URL,
        json={
            "title": "Lunch",
            "amount": 100,
            "category": "Food",
            "date": "31-07-2026",
        },
    )

    assert response.status_code == 422


# =====================================================
# GET EXPENSES
# =====================================================

def test_get_empty_expenses(client):
    response = client.get(BASE_URL)

    assert response.status_code == 200
    assert response.json() == []


def test_get_all_expenses(client):
    create_sample_expense(client)

    response = client.get(BASE_URL)

    assert response.status_code == 200

    data = response.json()

    assert len(data) == 1
    assert data[0]["title"] == "Lunch"


def test_filter_by_category(client):
    create_sample_expense(
        client,
        title="Lunch",
        amount=200,
        category="Food",
    )

    create_sample_expense(
        client,
        title="Bus",
        amount=100,
        category="Travel",
    )

    response = client.get(
        BASE_URL,
        params={"category": "Food"},
    )

    assert response.status_code == 200

    data = response.json()

    assert len(data) == 1
    assert data[0]["category"] == "Food"


def test_category_trimming(client):
    create_sample_expense(
        client,
        category="   Food   ",
    )

    response = client.get(
        BASE_URL,
        params={"category": "food"},
    )

    assert response.status_code == 200
    assert len(response.json()) == 1


def test_case_insensitive_category_filter(client):
    create_sample_expense(
        client,
        category="Food",
    )

    response = client.get(
        BASE_URL,
        params={"category": "food"},
    )

    assert response.status_code == 200
    assert len(response.json()) == 1


# =====================================================
# TOTALS
# =====================================================

def test_total_empty(client):
    response = client.get(f"{BASE_URL}/total")

    assert response.status_code == 200
    assert response.json()["total"] == 0


def test_calculate_total(client):
    create_sample_expense(
        client,
        amount=200,
        category="Food",
    )

    create_sample_expense(
        client,
        amount=300,
        category="Travel",
    )

    response = client.get(f"{BASE_URL}/total")

    assert response.status_code == 200
    assert response.json()["total"] == 500


def test_calculate_total_by_category(client):
    create_sample_expense(
        client,
        amount=200,
        category="Food",
    )

    create_sample_expense(
        client,
        amount=300,
        category="Food",
    )

    create_sample_expense(
        client,
        amount=100,
        category="Travel",
    )

    response = client.get(
        f"{BASE_URL}/total",
        params={"category": "Food"},
    )

    assert response.status_code == 200
    assert response.json()["total"] == 500


# =====================================================
# DELETE
# =====================================================

def test_delete_expense(client):
    response = create_sample_expense(client)

    expense_id = response.json()["id"]

    delete_response = client.delete(
        f"{BASE_URL}/{expense_id}"
    )

    assert delete_response.status_code == 204

    response = client.get(BASE_URL)

    assert response.status_code == 200
    assert len(response.json()) == 0


def test_delete_twice(client):
    response = create_sample_expense(client)

    expense_id = response.json()["id"]

    first_delete = client.delete(
        f"{BASE_URL}/{expense_id}"
    )

    assert first_delete.status_code == 204

    second_delete = client.delete(
        f"{BASE_URL}/{expense_id}"
    )

    assert second_delete.status_code == 404


def test_delete_nonexistent_expense(client):
    fake_uuid = "123e4567-e89b-12d3-a456-426614174000"

    response = client.delete(
        f"{BASE_URL}/{fake_uuid}"
    )

    assert response.status_code == 404


def test_invalid_uuid(client):
    response = client.delete(
        f"{BASE_URL}/abc"
    )

    assert response.status_code == 422