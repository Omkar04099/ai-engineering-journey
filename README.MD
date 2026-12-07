# AI Engineering Journey

A hands-on learning journey from professional React development toward AI Engineering, with a focus on strong Python, backend, database, and applied AI fundamentals.

## Learning Progress

### Phase 1: Python Fundamentals

- [x] Days 1–3: Python data structures, functions, loops, and data processing
- [x] Day 4: Automated testing with `unittest`
- [x] Day 5: Input validation and defensive programming
- [x] Day 6: Modules, packages, and project structure
- [x] Day 7: Exception handling
- [x] Day 8: File handling and JSON persistence
- [x] Day 9: Temporary files and testing practices
- [x] Day 10: Numeric validation and integration testing

### Phase 2: FastAPI and Backend Development

- [x] Days 11–14: FastAPI fundamentals, REST APIs, Pydantic validation, and pytest
- [x] Days 15–17: SQL, PostgreSQL setup, Psycopg connectivity, transactions, and reusable database operations
- [x] Day 18: Completed PostgreSQL CRUD functions, generated ID retrieval, and initial database tests
- [x] Day 19: Completed database CRUD tests and practised pytest fixtures, teardown, and test isolation
- [x] Day 20: Rebuilt PostgreSQL-backed Products API CRUD routes from memory and reviewed request/response models, validation, and HTTP status codes
- [x] Day 21: Integrated PostgreSQL with the FastAPI Expense API, replaced in-memory storage, and manually verified CRUD endpoints
- [x] Day 22: Added API-level tests for database-backed Expense endpoints using pytest and FastAPI TestClient
- [x] Day 23: Improved API test cleanup using try/finally, tracked partially created test records, and handled individual deletion errors
- [x] Day 24: Used monkeypatch to simulate a deletion failure and verified that cleanup continues for remaining records
- [x] Day 25: Learned ORM fundamentals, ORM models, object persistence, transactions, and the difference between ORM operations and direct SQL
- [x] Day 26: Completed SQLAlchemy ORM integration for all Expense API CRUD endpoints, verified API behaviour, and passed the full test suite

## Current Database Progress

- Created the local PostgreSQL database `expense_tracker_db` and the `products` table.
- Established Python-to-PostgreSQL connectivity using Psycopg 3.
- Configured database credentials through `.env` and `python-dotenv`.
- Implemented reusable PostgreSQL CRUD operations and practised parameterized SQL, transaction handling, generated IDs, and Psycopg context managers.
- Created a separate PostgreSQL test database to isolate automated tests from development data.
- Practised pytest fixtures, teardown, temporary records, test isolation, `monkeypatch`, and resilient cleanup using `try/finally`.
- Integrated PostgreSQL with the FastAPI Expense API and replaced its in-memory storage.
- Implemented database-backed GET-all, GET-by-ID, POST, PUT, PATCH, and DELETE expense endpoints using direct SQL.
- Used `model_dump(exclude_unset=True)` for partial updates and an allowlist for dynamic PATCH column names.
- Added Pydantic validation for positive amounts, non-empty titles/categories, null rejection in PATCH, and rupee-prefixed amount strings.
- Added API-level tests using FastAPI `TestClient` and a separate test database.
- Learned ORM fundamentals: model-to-table mapping, object-to-row mapping, sessions, persistence, transactions, commit, and rollback.
- Configured SQLAlchemy's Engine to use PostgreSQL through the Psycopg 3 driver, with credentials loaded from `.env`.
- Created a declarative `Base` and mapped the `Expense` class to the existing `expenses` table.
- Configured a Session factory with `sessionmaker` and a FastAPI database dependency that yields and closes a request-scoped Session.
- Configured the Pydantic response model with `from_attributes=True` to serialize SQLAlchemy ORM objects.
- Migrated all six Expense API operations to SQLAlchemy ORM:
  - GET all expenses using `select()`, `db.scalars()`, and `.all()`.
  - GET one expense using `db.scalar()` and a filter.
  - POST using an ORM instance, `db.add()`, and `db.commit()`.
  - PUT by loading an existing ORM object and replacing its editable fields.
  - PATCH using `model_dump(exclude_unset=True)` and `setattr()` for supplied fields.
  - DELETE using `db.delete()` and `db.commit()`.
- Removed the obsolete Psycopg `connection.py` and `operations.py` modules from the active `database/` package after migrating the endpoints. Their earlier implementation remains in the learning notes for reference.
- Kept the test database isolated through FastAPI dependency overrides and a dedicated SQLAlchemy test Session.
- Verified the final test suite: **14 passed in 1.15 seconds, with no warnings**.

## Current Project Structure

```text
fastapi-learning/
├── database/
│   ├── __init__.py
│   ├── base.py
│   ├── dependencies.py
│   ├── engine.py
│   ├── models.py
│   └── session.py
├── tests/
│   └── test_expense_validation.py
├── main.py
├── test_main.py
├── .env
└── .gitignore
```

The structure above reflects the active SQLAlchemy implementation. The virtual environment and Python cache directories are omitted.

## Remaining Work

- Review the completed SQLAlchemy implementation and understand the responsibilities of the Engine, Session, ORM model, and FastAPI dependency.
- Review transaction handling and error paths, including what happens if a database operation fails before commit.
- Strengthen automated coverage for any endpoint scenarios that are currently verified only manually, particularly PUT and additional PATCH validation cases.
- Continue with database relationships and more advanced SQLAlchemy querying before moving deeper into AI engineering.

## Next Session

Review the completed Day 26 ORM implementation and identify any remaining test gaps. Then continue the backend roadmap with the next database/SQLAlchemy topic, one concept at a time.
