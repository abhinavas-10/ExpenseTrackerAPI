# AI Usage Notes

## AI Tool Used

- ChatGPT

## How AI Was Used

AI was used as a programming assistant to:

- Explain FastAPI concepts
- Suggest project structure
- Review code quality
- Suggest improvements for validation
- Recommend testing scenarios
- Improve documentation

## Development Process

All implementation was reviewed and integrated manually. The code was tested after each major change using FastAPI and Pytest.

## Manual Decisions

I made the following implementation decisions:

- Used UUIDs for expense identifiers.
- Chose JSON file storage instead of a database.
- Organized the application into models, routes, storage, and tests.
- Added validation for empty and whitespace-only fields.
- Wrote additional edge-case tests beyond the minimum requirements.

## Testing

The application was tested using Pytest and FastAPI's TestClient. All endpoints and validation scenarios were verified before submission.