from fastapi import FastAPI

from .routes import router

app = FastAPI(
    title="Smart Expense Tracker API",
    description="""
A RESTful API for managing personal expenses.

## Features

- Create expenses
- View all expenses
- Filter expenses by category
- Calculate total expenses
- Calculate totals by category
- Delete expenses

Built using FastAPI and Pydantic.
""",
    version="1.0.0",
    contact={
        "name": "Abhinav A S",
        "email": "abhinavashok@gmail.com.com",  # Replace with your email
    },
    license_info={
        "name": "MIT",
    },
    openapi_tags=[
        {
            "name": "Home",
            "description": "Welcome and API information.",
        },
        {
            "name": "Expenses",
            "description": "Operations for creating, retrieving, filtering, calculating totals, and deleting expenses.",
        },
    ],
)

app.include_router(router)


@app.get(
    "/",
    tags=["Home"],
    summary="Home",
    description="Returns a welcome message and documentation link."
)
def home():
    return {
        "message": "Welcome to the Smart Expense Tracker API!",
        "documentation": "/docs",
        "version": app.version,
    }