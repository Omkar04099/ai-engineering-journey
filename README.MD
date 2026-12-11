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
- [x] Day 20: Rebuilt PostgreSQL-backed Products API CRUD routes from memory
- [x] Day 21: Integrated PostgreSQL with the FastAPI Expense API
- [x] Day 22: Added API-level tests using pytest and FastAPI TestClient
- [x] Day 23: Improved API test cleanup using try/finally and tracked partially created records
- [x] Day 24: Used monkeypatch to simulate deletion failures and verify cleanup continuation
- [x] Day 25: Learned ORM fundamentals, object persistence, and transactions
- [x] Day 26: Completed SQLAlchemy ORM integration for all Expense API CRUD endpoints
- [x] Day 27: Added SQLAlchemy User–Expense relationships; practised Python and SQL aggregation
- [x] Day 27 Follow-up: Enforced the required User relationship during expense creation and synchronized the test database schema

### Phase 3: LLM Fundamentals and Applied AI

- [x] Day 28: Introduction to LLMs, tokenization, next-token prediction, training vs. inference, parameters, weights, bias, and basic neuron calculations
- [x] Day 29: Revised neuron fundamentals and learned activation functions, including ReLU, Sigmoid, and Tanh
- [x] Day 30: Learned self-attention fundamentals, including Queries, Keys, Values, attention scores, Softmax, and weighted Value aggregation

## Current Database Progress

- Created the local PostgreSQL database `expense_tracker_db` and the `products` table.
- Established Python-to-PostgreSQL connectivity using Psycopg 3.
- Configured database credentials through `.env` and `python-dotenv`.
- Implemented reusable PostgreSQL CRUD operations and practised parameterized SQL, transaction handling, generated IDs, and Psycopg context managers.
- Created a separate PostgreSQL test database to isolate automated tests from development data.
- Practised pytest fixtures, teardown, temporary records, test isolation, `monkeypatch`, and resilient cleanup using `try/finally`.
- Integrated PostgreSQL with the FastAPI Expense API and replaced its in-memory storage.
- Initially implemented database-backed CRUD endpoints using direct SQL.
- Migrated all six Expense API operations to SQLAlchemy ORM.
- Configured SQLAlchemy Engine, declarative Base, Session factory, and request-scoped FastAPI database dependency.
- Added Pydantic response serialization using `ConfigDict(from_attributes=True)`.
- Added a `users` table and a non-nullable `expenses.user_id` foreign key.
- Added SQLAlchemy `User` and `Expense` relationships using `ForeignKey`, `relationship()`, and `back_populates`.
- Verified relationship navigation in both directions: `user.expenses` and `expense.user`.
- Practised default lazy loading when accessing a user's expenses.
- Removed obsolete direct-SQL modules from the active database package after the ORM migration.
- Added a default user to the test database and migrated its `expenses` table to include the required `user_id` foreign key.
- Updated expense creation to retrieve the default user and associate the new expense through `new_expense.user`.
- Kept ownership assignment inside the backend rather than accepting user ownership fields from the client request.
- Verified that the API returns `404 Not Found` if the configured default user does not exist.
- Strengthened API tests for PUT persistence, invalid PATCH input, and expense creation with the required user relationship.

## Python and SQL Practice

- Completed independent loop-and-dictionary exercises for category totals and department salary aggregation.
- Practised filtering records before aggregation using `continue`.
- Built nested dictionaries to track department totals, employee counts, and highest salaries.
- Compared Python aggregation with SQL aggregation using `GROUP BY`.
- Practised `SUM()`, `COUNT()`, `MAX()`, and `AVG()`.
- Learned the difference between `WHERE` (row filtering before grouping) and `HAVING` (group filtering after aggregation).
- Practised sorting aggregated results with `ORDER BY`.
- Wrote SQL queries combining filtering, grouping, aggregate conditions, and sorting.
- These SQL aggregation exercises were query-writing exercises; live execution against an `employees` table is not recorded.

## LLM Fundamentals Progress

### LLM Basics

- Learned the basic purpose of a Large Language Model.
- Understood tokenization as converting text into tokens and token IDs.
- Learned the autoregressive next-token prediction process.
- Distinguished model training from inference.
- Understood that inference uses learned model parameters rather than the original training dataset.

### Neural Network Fundamentals

- Learned what model parameters are.
- Understood weights as values controlling input contributions in simplified neuron calculations.
- Understood bias as an additional learned value added to the weighted sum.
- Practised weighted-sum calculations with multiple inputs and negative weights.
- Learned why activation functions are used after a neuron's weighted-sum calculation.
- Introduced ReLU, Sigmoid, and Tanh.
- Understood the distinction between a neuron's weighted sum and its activated output.

### Attention and Self-Attention Fundamentals

- Learned why a token's representation can benefit from information from other tokens in the same sequence.
- Introduced the Query (Q), Key (K), and Value (V) concepts.
- Understood Query as the representation used to look for relevant information.
- Understood Key as the representation used to calculate relevance to a Query.
- Understood Value as the information contributed by a token.
- Learned that Query-Key dot products produce attention scores.
- Understood Softmax as the operation that converts scores into normalized attention weights.
- Learned that attention weights determine how strongly each Value contributes to the final result.
- Practised combining Values through a weighted sum.
- Understood that the resulting representation incorporates contextual information from multiple tokens.

The self-attention concepts were introduced through small numerical and language examples. Scaled dot-product attention, multi-head attention, positional encoding, and the complete Transformer architecture have not yet been covered.

## Current Backend Project Structure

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
│   ├── __init__.py
│   ├── test_expense_validation.py
│   └── test_relationship.py
├── main.py
├── test_main.py
├── .env
└── .gitignore
```

The structure reflects the active SQLAlchemy implementation and the relationship verification script. The exact contents of `tests/` may evolve as the test suite is reorganized. The virtual environment and Python cache directories are omitted.

## Current Test Status

Latest reported API test run:

```text
16 passed
```

The suite covers expense CRUD operations, request validation, missing records, PUT and PATCH behaviour, and expense creation with the required User relationship.

## Remaining Work

### Backend Practice

- Continue practising SQL JOINs, starting with `INNER JOIN` and `LEFT JOIN`.
- Strengthen SQLAlchemy relationship querying and understand loading strategies.
- Review transaction handling and database error paths.
- Continue improving automated API test coverage and test isolation.
- Maintain backend interview practice alongside AI learning.

### AI Engineering

- Continue learning attention and Transformer fundamentals.
- Understand scaled dot-product attention and why scaling is needed.
- Learn multi-head attention and positional encoding.
- Understand how the Transformer architecture combines its components.
- Progress gradually toward embeddings, LLM API integration, RAG, and AI agents.
- Build practical projects as the fundamentals become clear.

## Next Learning Session

**Day 31: Deepening Self-Attention and Transformer Fundamentals**

Planned learning sequence:

1. Briefly revise Query, Key, Value, attention scores, Softmax, and weighted aggregation.
2. Understand why scaled dot-product attention divides scores by the square root of the Key dimension.
3. Practise the calculation with a small example.
4. Introduce multi-head attention only after the scaling concept is clear.

The priority is understanding the fundamentals, not rushing through the roadmap.