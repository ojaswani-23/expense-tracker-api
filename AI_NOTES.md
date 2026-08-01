# AI_NOTES.md

# AI Usage Notes

## 1. AI-Generated vs. Manual Work

### AI-assisted work
- Helped create the Expense data model using Pydantic.
- Assisted with implementing the REST API endpoints.
- Generated the initial test cases and project documentation.

### My work
- Reviewed and understood all AI-generated code before using it.
- Fixed import issues related to the project structure.
- Corrected the automatic UUID generation for expense IDs.
- Verified and updated request validation according to the assignment requirements.
- Implemented and verified the Monthly Summary bonus endpoint.
- Updated the test cases to match the final API behavior.
- Tested all endpoints using Swagger UI.
- Verified that all tests passed successfully before submission.

---

## 2. Validation, Testing, and Changes

After generating code with AI, I manually reviewed and tested the implementation.

Changes made include:
- Fixed module import issues.
- Corrected expense ID generation to use UUID instead of placeholder values.
- Updated request validation to match the required expense fields.
- Fixed API tests to include the required date field.
- Updated expected HTTP status codes in the tests.
- Verified CRUD operations using Swagger UI.
- Ran the complete test suite using pytest and confirmed all tests passed.

---

## 3. AI Suggestions Not Used

Some AI suggestions were intentionally not used.

- I avoided adding a database because the assignment explicitly allowed JSON file storage.
- I did not implement additional endpoints beyond the assignment requirements, except for the optional Monthly Summary bonus feature.
- I kept the implementation simple and focused on the required functionality instead of adding unnecessary abstractions or extra libraries.

---

## Final Verification

Before submission I verified that:

- All required endpoints work correctly.
- Swagger documentation is available.
- Data is stored correctly in the local JSON file.
- The project starts using the commands provided in the README.
- All tests pass successfully using pytest.