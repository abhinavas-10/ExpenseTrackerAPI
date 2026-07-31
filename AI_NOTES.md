# AI Usage Notes

## AI Tool Used
- ChatGPT

## How AI Was Used
ChatGPT was used as a programming assistant to:
- Explain FastAPI concepts.
- Suggest a suitable project structure.
- Review code quality.
- Suggest validation improvements.
- Recommend test cases and edge cases.
- Improve documentation.

## AI-Generated vs. My Work

### AI Assistance
- Suggested project structure.
- Provided explanations of FastAPI features.
- Suggested improvements for validation and testing.
- Helped review code quality and debugging.

### Implemented by Me
- Implemented the API endpoints.
- Integrated all code into the project.
- Organized the application modules.
- Wrote and modified the final implementation.
- Tested every endpoint.
- Fixed bugs and resolved import, project structure, and testing issues.

## Validation and Changes
Every AI suggestion was reviewed before being used.

I manually:
- Added UUID-based expense IDs.
- Chose JSON file storage instead of a database.
- Added validation for empty and whitespace-only fields.
- Improved error handling.
- Added additional edge-case tests beyond the minimum requirements.
- Verified the application by running all tests with Pytest until all tests passed.

## AI Suggestions Not Used
I decided not to implement Docker support because the assignment required choosing at most one optional bonus. Since FastAPI already provides OpenAPI/Swagger documentation, I kept the project simple and used the built-in Swagger documentation instead.

## Testing
The application was tested using Pytest and FastAPI's TestClient.

The final test suite verifies:
- Creating expenses
- Retrieving expenses
- Filtering by category
- Calculating totals
- Deleting expenses
- Input validation
- Invalid UUID handling
- Edge cases

All tests passed successfully before submission.
