from uuid import UUID

from fastapi import (
    APIRouter,
    HTTPException,
    Query,
    Response,
    status,
)

from .models import Expense, ExpenseCreate
from .storage import ExpenseStorage

router = APIRouter(
    prefix="",
    tags=["Expenses"],
)

storage = ExpenseStorage()


@router.post(
    "/expenses",
    response_model=Expense,
    status_code=status.HTTP_201_CREATED,
    summary="Create a new expense",
    description="Create and store a new expense."
)
def create_expense(expense: ExpenseCreate):
    """
    Create a new expense.
    """

    new_expense = Expense(**expense.model_dump())

    storage.add_expense(new_expense)

    return new_expense


@router.get(
    "/expenses",
    response_model=list[Expense],
    summary="Get expenses",
    description="Retrieve all expenses or filter them by category."
)
def get_expenses(
    category: str | None = Query(
        default=None,
        description="Filter expenses by category."
    )
):
    """
    Retrieve expenses.

    - If no category is provided, returns all expenses.
    - If a category is provided, returns only matching expenses.
    """

    if category:
        return storage.filter_by_category(category)

    return storage.get_all_expenses()


@router.get(
    "/expenses/total",
    summary="Calculate total expenses",
    description="Calculate the total amount of all expenses or a specific category."
)
def get_total(
    category: str | None = Query(
        default=None,
        description="Calculate the total for a specific category."
    )
):
    """
    Calculate expense totals.

    - Without a category: returns the total of all expenses.
    - With a category: returns the total for that category.
    """

    if category:
        return {
            "category": category,
            "total": storage.calculate_total_by_category(category),
        }

    return {
        "total": storage.calculate_total(),
    }


@router.delete(
    "/expenses/{expense_id}",
    status_code=status.HTTP_204_NO_CONTENT,
    summary="Delete an expense",
    description="Delete an expense using its unique ID."
)
def delete_expense(expense_id: UUID):
    """
    Delete an expense by its UUID.
    """

    deleted = storage.delete_expense(expense_id)

    if not deleted:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Expense not found.",
        )

    return Response(status_code=status.HTTP_204_NO_CONTENT)