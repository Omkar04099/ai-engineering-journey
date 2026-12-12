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

- [x] Day 28: LLM basics, tokenization, next-token prediction, training vs. inference, parameters, weights, bias, and basic neuron calculations
- [x] Day 29: Neuron fundamentals and activation functions: ReLU, Sigmoid, and Tanh
- [x] Day 30: Self-attention fundamentals: Queries, Keys, Values, attention scores, Softmax, and weighted Value aggregation
- [x] Day 31: Scaled dot-product attention, the role of the Key dimension, Softmax behaviour, and numerical stability
- [x] Day 32: Multi-head attention, per-head dimensions, concatenation, output projection, and matrix-dimension practice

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

- Learned what a Large Language Model is and how it generates text through autoregressive next-token prediction.
- Understood tokenization, tokens, and token IDs.
- Distinguished model training from inference.
- Understood model parameters, weights, and bias.

### Neural Network Fundamentals

- Practised weighted-sum calculations using multiple inputs and weights.
- Learned why activation functions introduce nonlinearity.
- Studied ReLU, Sigmoid, and Tanh, including their output ranges and behaviour.

### Attention and Self-Attention

- Learned why a token can use information from other tokens in the same sequence.
- Understood Query (Q), Key (K), and Value (V) representations.
- Learned how Query-Key dot products produce attention scores.
- Understood how Softmax converts scores into normalized attention weights.
- Practised weighted aggregation of Value vectors to produce contextual representations.

### Scaled Dot-Product Attention

- Learned the formula:

  \[
  \text{Attention}(Q,K,V)=
  \text{softmax}\left(\frac{QK^T}{\sqrt{d_k}}\right)V
  \]

- Understood \(d_k\) as the Key dimension.
- Learned why dividing by \(\sqrt{d_k}\) helps control score magnitudes and avoid excessively concentrated Softmax distributions.
- Practised the full numerical sequence: dot products, scaling, Softmax, and weighted Value aggregation.
- Introduced the numerical-stability technique of subtracting the maximum score before applying Softmax.

### Multi-Head Attention

- Learned that multiple attention heads operate in parallel using separate learned Query, Key, and Value projections.
- Understood that heads can learn different attention patterns; their roles are not manually assigned.
- Practised calculating per-head dimensions using `d_model / number_of_heads`.
- Learned that head outputs are concatenated rather than added or averaged.
- Understood the role of the learned output projection \(W^O\), which mixes information from the concatenated heads.
- Practised concatenation and matrix multiplication, including checking compatible matrix dimensions.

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

- Learn positional information and why Transformers need information about token order.
- Understand the main components of the Transformer architecture at a practical conceptual level.
- Move toward LLM API integration, structured outputs, streaming, and tool/function calling.
- Then study embeddings, vector search, and Retrieval-Augmented Generation (RAG).
- Progress to AI agents, workflow orchestration, evaluation, and production deployment.
- Build practical projects as the fundamentals become clear.

## Next Learning Session

**Day 33: Positional Information in Transformers**

Planned learning sequence:

1. Understand the problem: self-attention alone does not inherently encode token order.
2. Learn how positional information is added to token representations.
3. Understand the purpose of positional encodings/embeddings at a conceptual level.
4. Work through a small example and verify understanding before moving on.

The priority is understanding the fundamentals, not rushing through the roadmap.
