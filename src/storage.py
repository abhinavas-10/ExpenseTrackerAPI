import json
from pathlib import Path
from typing import List
from uuid import UUID

from pydantic import ValidationError

from .models import Expense


BASE_DIR = Path(__file__).resolve().parent


class ExpenseStorage:
    """
    Handles reading from and writing to the expenses.json file.
    """

    def __init__(self, file_path: str = "expenses.json"):
        self.file_path = BASE_DIR / file_path

        # Create the file if it doesn't exist
        if not self.file_path.exists():
            self.file_path.write_text("[]", encoding="utf-8")

    def load_expenses(self) -> List[Expense]:
        """
        Load all expenses from the JSON file.

        Returns:
            List[Expense]: List of valid expenses.
            Returns an empty list if the file is empty, missing,
            contains invalid JSON, or contains no valid records.
        """
        try:
            if self.file_path.stat().st_size == 0:
                return []

            with self.file_path.open("r", encoding="utf-8") as file:
                data = json.load(file)

        except (FileNotFoundError, json.JSONDecodeError):
            return []

        expenses = []

        for item in data:
            try:
                expenses.append(Expense.model_validate(item))
            except ValidationError:
                # Skip invalid records
                continue

        return expenses

    def save_expenses(self, expenses: List[Expense]) -> None:
        """
        Save all expenses to the JSON file.
        """
        with self.file_path.open("w", encoding="utf-8") as file:
            json.dump(
                [expense.model_dump(mode="json") for expense in expenses],
                file,
                indent=4,
                ensure_ascii=False,
            )

    def get_all_expenses(self) -> List[Expense]:
        """
        Return all stored expenses.
        """
        return self.load_expenses()

    def add_expense(self, expense: Expense) -> Expense:
        """
        Add a new expense.

        Raises:
            ValueError: If an expense with the same ID already exists.
        """
        expenses = self.load_expenses()

        if any(existing.id == expense.id for existing in expenses):
            raise ValueError(f"Expense with ID {expense.id} already exists.")

        expenses.append(expense)
        self.save_expenses(expenses)

        return expense

    def delete_expense(self, expense_id: UUID) -> bool:
        """
        Delete an expense by its ID.

        Returns:
            bool: True if deleted, False if not found.
        """
        expenses = self.load_expenses()

        updated_expenses = [
            expense
            for expense in expenses
            if expense.id != expense_id
        ]

        if len(updated_expenses) == len(expenses):
            return False

        self.save_expenses(updated_expenses)

        return True

    def filter_by_category(self, category: str) -> List[Expense]:
        """
        Return all expenses in the specified category.

        Category matching is case-insensitive.
        """
        normalized_category = category.strip().casefold()

        return [
            expense
            for expense in self.load_expenses()
            if expense.category.strip().casefold() == normalized_category
        ]

    def calculate_total(self) -> float:
        """
        Calculate the total amount of all expenses.
        """
        return sum(
            expense.amount
            for expense in self.load_expenses()
        )

    def calculate_total_by_category(self, category: str) -> float:
        """
        Calculate the total amount for a specific category.
        """
        normalized_category = category.strip().casefold()

        return sum(
            expense.amount
            for expense in self.load_expenses()
            if expense.category.strip().casefold() == normalized_category
        )