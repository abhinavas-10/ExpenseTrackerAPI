import datetime
from uuid import UUID, uuid4

from pydantic import BaseModel, Field, field_validator


class ExpenseCreate(BaseModel):
    """
    Represents the data required to create a new expense.
    """

    title: str = Field(
        ...,
        min_length=1,
        description="Title of the expense.",
    )

    amount: float = Field(
        ...,
        gt=0,
        description="Expense amount. Must be greater than zero.",
    )

    category: str = Field(
        ...,
        min_length=1,
        description="Expense category.",
    )

    date: datetime.date = Field(
        ...,
        description="Expense date in YYYY-MM-DD format.",
    )

    @field_validator("title")
    @classmethod
    def validate_title(cls, value: str) -> str:
        value = value.strip()
        if not value:
            raise ValueError("Title cannot be empty.")
        return value

    @field_validator("category")
    @classmethod
    def validate_category(cls, value: str) -> str:
        value = value.strip()
        if not value:
            raise ValueError("Category cannot be empty.")
        return value.title()


class Expense(ExpenseCreate):
    """
    Represents an expense stored in the application.
    """

    id: UUID = Field(
        default_factory=uuid4,
        description="Unique identifier for the expense.",
    )