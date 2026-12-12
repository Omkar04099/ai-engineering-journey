# Python Fundamentals — Days 1–9

A reference for concepts practised in the Expense Analyzer project. Keep examples aligned with the current implementation; when behaviour changes, update the tests and notes together.

## Day 1: Core Python

### Lists, dictionaries, and loops

- A **list** stores multiple items; a **dictionary** stores key-value pairs.
- A list of dictionaries represents records:

```python
expenses = [
    {"category": "food", "amount": 150},
    {"category": "travel", "amount": 80},
]

for expense in expenses:
    print(expense["amount"])
```

- For dictionaries, `in` checks keys by default.
- `len(items)` counts items, `sum(numbers)` adds values, and `items.append(value)` adds an item to a list.

### Functions and return values

- Functions organize reusable logic and should use arguments rather than hidden global data.
- `return None`, `return []`, and `return 0` have different meanings.
- Empty-input behaviour depends on the function: filtering often returns `[]`, totals return `0`, and averages need an explicit design choice.

```python
def calculate_total(expenses):
    total = 0
    for expense in expenses:
        total += expense["amount"]
    return total
```

## Day 2: Filtering, Aggregation, and Copies

- Build a new result list when filtering; avoid accidentally modifying the input.
- An accumulator keeps a running result, such as a total or count.
- A dictionary can track category totals, counts, and statistics.
- Check that the count is greater than zero before calculating an average. A total of zero can still be valid data.
- **Assignment** (`backup = original`): both variables refer to the same object.
- **Shallow copy** (`original.copy()`): creates a new outer container, but nested mutable objects may still be shared.
- **Deep copy** (`copy.deepcopy(original)`): recursively copies nested objects.
- One pass over `n` records is generally `O(n)`. A single-pass summary can calculate totals and counts together.

```python
import copy

original = {"name": "Laptop", "specs": {"ram": 16}}
shallow = original.copy()
deep = copy.deepcopy(original)

shallow["specs"]["ram"] = 32  # Also changes original["specs"]["ram"]
deep["specs"]["ram"] = 64     # Does not change original
```

## Day 3: Dictionary-Based Data Processing

Three common patterns:

1. **Counting:** use each item as a key and increment its count.
2. **Grouping:** use a key such as category, with a list of matching records as the value.
3. **Aggregation:** maintain running totals, counts, or quantities for each key.

```python
def summarize_orders(orders):
    summary = {}
    for order in orders:
        product = order["product"]
        if product in summary:
            summary[product] += order["quantity"]
        else:
            summary[product] = order["quantity"]
    return summary
```

An empty list makes a `for` loop run zero times, so initialized results such as `{}` can be returned naturally. A zero-valued record still contributes to the record count.

## Day 4: Automated Testing

Automated tests check expected behaviour and help catch regressions. Passing tests increases confidence only for behaviours actually tested.

```python
assert calculate_total(expenses) == 350, "Total is incorrect"
```

Regular `assert` statements can be disabled when Python runs in optimized mode.

With `unittest`:
- `unittest.TestCase` groups related tests.
- Test method names should begin with `test_`.
- `self.assertEqual(actual, expected)` checks equality.
- `self.assertTrue(value)` and `self.assertFalse(value)` check truthiness.
- `self.assertIsNone(result)` checks that a result is `None`.

```python
import unittest
from expense_analyzer import calculate_total

class TestExpenseAnalyzer(unittest.TestCase):
    def test_calculate_total(self):
        expenses = [
            {"category": "food", "amount": 100},
            {"category": "travel", "amount": 250},
        ]
        self.assertEqual(calculate_total(expenses), 350)
```

Run tests from the Python project directory:

```bash
python -m unittest test_expense_analyzer.py -v
```

Include cases that exercise different paths through the function and rerun tests after code changes.

## Day 5: Input Validation and Defensive Programming

- `isinstance(value, dict)` checks whether a value is a dictionary.
- `"amount" not in expense` checks whether a dictionary key is missing.
- Distinguish a missing key from a key whose value is `0`. Zero can be valid data.
- Technical validation checks type and structure; business validation checks application-specific rules.
- `return` terminates the function; `continue` skips the current loop iteration; `break` terminates the loop.

The `calculate_total_safe()` exercise rules:
- Top-level input must be a list; otherwise return `"Invalid expenses"`.
- Skip records that are not dictionaries, lack `"amount"`, have an exact amount type other than `int`, or have negative amounts.
- Include zero and positive integer amounts.
- Return the total of accepted records.

```python
def calculate_total_safe(expenses):
    if not isinstance(expenses, list):
        return "Invalid expenses"

    total = 0
    for expense in expenses:
        if not isinstance(expense, dict):
            continue
        elif "amount" not in expense:
            continue
        elif type(expense["amount"]) is not int:
            continue
        elif expense["amount"] < 0:
            continue
        else:
            total += expense["amount"]
    return total
```

Avoid `if not expense.get("amount")` when zero is valid; use `"amount" not in expense` to check key existence. Production systems may need to log rejected records rather than silently skipping them.

## Day 6: Python Modules, Packages, and Project Structure

- A **module** is a Python file containing code.
- A **package** organizes related modules under a common directory.
- `expense_analyzer/` is a package; `__init__.py` can expose selected functions.

```text
python-fundamentals/
├── expense_analyzer/
│   ├── __init__.py
│   ├── calculations.py
│   ├── filters.py
│   └── validations.py
├── main.py
├── test_expense_analyzer.py
└── notes.md
```

Import directly from a module:

```python
from expense_analyzer.calculations import calculate_total
```

A package can re-export selected functions in `__init__.py`:

```python
from .calculations import calculate_total
```

- `calculations.py`: totals, averages, highest expenses, and summaries.
- `filters.py`: filtering and grouping.
- `validations.py`: defensive validation and safe total calculation.

Keep reusable functions in modules and application execution in `main.py`:

```python
if __name__ == "__main__":
    main()
```

Python executes a module's top-level statements when it is first imported into a process. Imported modules are normally cached in `sys.modules`; a function body executes when called. After refactoring, run tests, confirm imports resolve, run `main.py`, and verify behaviour is preserved.

## Day 7: Exception Handling

Common exceptions:
- `TypeError`: an operation receives an incompatible type.
- `ValueError`: a value is invalid for the operation.
- `KeyError`: a dictionary key does not exist.
- `ZeroDivisionError`: division by zero is attempted.
- `FileNotFoundError`: a requested file does not exist.
- `json.JSONDecodeError`: JSON text cannot be parsed.

`try` contains risky code; `except` handles a matching exception; `else` runs when `try` completes without an exception; `finally` is commonly used for cleanup. Prefer catching specific exceptions.

Practised `calculate_total_from_strings()` to convert string amounts, handle invalid numeric strings and missing keys, skip invalid records, preserve original data, and test these behaviours.

## Day 8: File Handling and JSON Persistence

- Use `open(path, mode)` to open a file.
- `with open(...) as file:` ensures the file is closed when the block exits.
- Common modes: `"r"` reads, `"w"` writes/truncates, `"a"` appends.
- `json.dump(data, file)` writes JSON to a file; `json.load(file)` reads JSON from a file.
- `json.dumps(data)` serializes to a JSON string; `json.loads(text)` parses a JSON string.

The project includes `save_expenses()` and `load_expenses(file_name="expenses.json")` in `persistent_expense_analyzer.py`.

The loader currently handles:
- Missing files (`FileNotFoundError`) by returning `[]`.
- Malformed JSON (`json.JSONDecodeError`) by returning `[]`.
- A JSON root value that is not a list by returning `[]`.
- A JSON list by returning that list; individual entries still need validation before they can be trusted.

Returning `[]` for malformed JSON is convenient for this exercise, but production applications may need to distinguish missing data from corrupted data.

## Day 9: Temporary Files, Test Lifecycle, Exception Assertions, and Data Validation

### Temporary files

- `tempfile.NamedTemporaryFile(mode="w", delete=False)` creates a named temporary file.
- `file.name` gives its path.
- With `delete=False`, closing the file does not delete it; cleanup must be performed explicitly.
- Close the file before reopening it by path when necessary, especially on Windows.

```python
import json
import os
import tempfile

with tempfile.NamedTemporaryFile(mode="w", delete=False) as file:
    json.dump([{"category": "food", "amount": 150}], file)
    temp_path = file.name

try:
    # Test using temp_path
    pass
finally:
    os.remove(temp_path)
```

The `finally` block ensures cleanup is attempted even if the assertion or code under test raises an exception.

### Test lifecycle and isolation

- `setUp()` runs before each test method.
- `tearDown()` runs after each test method when setup succeeds.
- Creating a separate temporary file for each test helps prevent one test's contents affecting another.

### Exception assertions

```python
with self.assertRaises(KeyError):
    get_expense_amount({"category": "food"})
```

- `assertRaises(ExceptionType)` passes only if the expected exception type is raised.
- `assertRaisesRegex(ExceptionType, pattern)` additionally checks that the exception message matches the pattern.
- If a function catches an exception internally and returns a fallback value, test that return value rather than expecting the exception to escape.

### JSON syntax vs. application-level validity

Valid JSON is not necessarily valid Expense Analyzer data:
- Malformed JSON cannot be parsed.
- A JSON dictionary is valid JSON, but the expected root structure is a list.
- A JSON list can still contain invalid expense records.

The current `load_expenses()` checks file existence, JSON parsing, and root type. The next planned change is to validate every list item before returning it.

### `is_valid_expense()` exercise

The validator checks an individual expense dictionary and returns `True` only when its expected structure and amount rules are satisfied.

Rules:
- Expense must be a dictionary.
- It must contain both `"category"` and `"amount"`.
- Amount must be an integer or float, excluding Boolean values.
- Amount must be non-negative.
- Otherwise return `False`.

```python
def is_valid_expense(expense):
    if not isinstance(expense, dict):
        return False
    if "amount" not in expense:
        return False
    if "category" not in expense:
        return False
    if isinstance(expense["amount"], bool):
        return False
    if not (
        isinstance(expense["amount"], int)
        or isinstance(expense["amount"], float)
    ):
        return False
    if expense["amount"] < 0:
        return False
    return True
```

Python's `bool` is a subclass of `int`, so `isinstance(True, int)` returns `True`. Explicitly reject Boolean amounts before the numeric check.

Test cases practised: valid integers, valid floats, Boolean and string amounts, missing category, missing amount, negative amount, and non-dictionary input.

### Test assertion lesson

Assert against the result of the function, not the input:

```python
output = is_valid_expense(["food", 150])
self.assertFalse(output)
```

`["food", 150]` is a non-empty list and is truthy. The function result is `False`, which is what the test must check.


**## Day 10: Numeric Validation and Integration Testing**

**### Non-finite numbers**

- `float("nan")` represents Not a Number.
- `float("inf")` and `float("-inf")` represent positive and negative infinity.
- Comparisons with NaN do not behave like normal numeric comparisons.
- Use `math.isfinite(value)` to reject NaN and infinity.

```python
import math

math.isfinite(150)          # True
math.isfinite(float("nan")) # False
math.isfinite(float("inf")) # False
```

**### Strict expense validation**

- Integrated `is_valid_expense()` into `load_expenses()`.
- Used `all()` with a generator expression to validate every expense.
- The entire dataset is rejected (`[]`) if any record is invalid.
- `all()` stops at the first `False` result (short-circuit evaluation).
- `all([])` returns `True`.

```python
if not all(is_valid_expense(expense) for expense in expenses):
    return []

return expenses
```

**### Testing**

Added tests for:
- NaN, positive infinity, and negative infinity.
- Valid and invalid expense lists.
- Invalid record types and amounts.

**Result: All 19 tests passed.**

## Day 11: Introduction to FastAPI

### Environment setup

- Created a virtual environment using `py -m venv venv`.
- Activated it using `.\venv\Scripts\Activate.ps1`.
- Installed FastAPI and Uvicorn.
- Uvicorn runs the FastAPI application using ASGI.
- `uvicorn main:app --reload` starts the development server.
- `/docs` provides interactive Swagger documentation.

### FastAPI fundamentals

- `app = FastAPI()` creates the application instance.
- `@app.get()` defines GET endpoints.
- `@app.post()` defines POST endpoints.
- FastAPI supports both `def` and `async def` route handlers.
- ASGI supports asynchronous communication and WebSockets.

### Request parameters

- Path parameters identify resources, e.g. `/users/{user_id}`.
- Query parameters provide optional or required filters, e.g. `/products?category=electronics&limit=10`.
- Parameters without defaults are required; parameters with defaults are optional.
- Type annotations allow FastAPI to validate and convert incoming parameters.

### Request bodies and Pydantic

- `BaseModel` defines structured request data.
- FastAPI parses JSON request bodies and validates them using Pydantic.
- `Field(gt=0)` enforces a value greater than zero.
- `Field(ge=0)` allows zero and positive values.
- `Field(min_length=1)` rejects empty strings.
- FastAPI automatically converts returned dictionaries into JSON responses.
- Invalid request data produces a validation error (HTTP 422).


# Day 12 — FastAPI REST API Fundamentals

## Topics Covered

### 1. HTTP Methods and CRUD

Learned the purpose of HTTP methods used in REST APIs:

| HTTP Method | Operation | Purpose |
|---|---|---|
| GET | Read | Retrieve resources |
| POST | Create | Create new resources |
| PUT | Update | Replace an existing resource |
| PATCH | Partial Update | Modify selected fields |
| DELETE | Delete | Remove a resource |

### 2. PUT vs PATCH

- PUT generally replaces the complete resource representation.
- PATCH modifies only the specified fields.
- Both methods can accept request bodies.

### 3. Request Models vs Response Models

Practised creating separate Pydantic models for incoming and outgoing data.

**ExpenseCreate:**
- Defines the fields expected from the client.
- Used to validate incoming request data.
- Does not contain server-generated fields such as `id`.
- Server-managed fields such as `created_by` and `is_deleted` should not be controlled by the client.

**ExpenseResponse:**
- Defines the structure of the API response.
- Includes the server-generated expense ID.
- Controls which fields are exposed to the frontend.

### 4. FastAPI Response Models

Learned how to use `response_model`:

```python
@app.get("/expenses/{expense_id}", response_model=ExpenseResponse)
def expense_response(expense_id: int):
    return {
        "id": expense_id,
        "title": "Electricity Bill",
        "amount": 1200,
        "category": "Utilities",
        "created_by": "Admin 123",
        "is_deleted": True
    }
```

FastAPI uses the response model to:
- Validate returned data.
- Serialize the response.
- Filter out fields not defined in the response model.
- Generate API documentation.

Important: Response filtering is useful for controlling exposed fields, but it does not replace authorization and security checks.

### 5. HTTP Status Codes

| Status Code | Meaning |
|---|---|
| 200 | OK |
| 201 | Created |
| 204 | No Content |
| 400 | Bad Request |
| 401 | Unauthorized |
| 403 | Forbidden |
| 404 | Not Found |
| 422 | Unprocessable Content |
| 500 | Internal Server Error |

Important distinctions:
- 404: Requested resource does not exist.
- 422: Request data failed validation.
- 204: Successful operation with no response body.

FastAPI automatically returns 422 for standard request validation failures.

# Day 13: FastAPI CRUD Operations and Python Variable Scope

## 1. Implementing CRUD Operations

Completed the CRUD functionality for the Expense API using FastAPI and Pydantic.

| Operation | HTTP Method | Endpoint | Expected Status |
|---|---|---|---|
| Create expense | POST | `/expenses` | 201 Created |
| Fetch all expenses | GET | `/expenses` | 200 OK |
| Fetch expense by ID | GET | `/expenses/{expense_id}` | 200 OK / 404 |
| Replace expense | PUT | `/expenses/{expense_id}` | 200 OK / 404 |
| Partially update expense | PATCH | `/expenses/{expense_id}` | 200 OK / 404 |
| Delete expense | DELETE | `/expenses/{expense_id}` | 204 No Content / 404 |

## 2. Request and Response Models

Used separate Pydantic models for different API responsibilities:

- `ExpenseCreate`: Validates expense creation and replacement input.
- `ExpenseResponse`: Defines the structure returned by the API, including the server-generated ID.
- `ExpenseUpdate`: Allows partial updates through optional fields.

## 3. PUT vs PATCH

**PUT**
- Replaces the editable fields of an existing resource.
- Requires all fields defined by `ExpenseCreate`.
- Preserves the original resource ID.

**PATCH**
- Updates only the fields provided by the client.
- Uses `model_dump(exclude_unset=True)` to exclude fields that were not supplied.

Example:

```python
expense.update(exp.model_dump(exclude_unset=True))
```

## 4. Python Mutable Objects and Variable Scope

Learned the difference between modifying an existing object and reassigning a variable.

**Modifying a mutable object:**

```python
expenses = []

def add_expense():
    expenses.append({"id": 1})
```

This works without `global` because the existing list is being modified.

**Reassigning a global variable:**

```python
counter = 1

def increment():
    global counter
    counter += 1
```

The `global` keyword tells Python that the function should use and modify the module-level variable.

Key distinction:

- `expenses.append(item)` modifies an existing list.
- `counter += 1` reassigns an integer variable.

## 5. Stable ID Generation

Initially, IDs were generated using:

```python
id = len(expenses) + 1
```

This caused duplicate IDs after deleting an expense.

Example:

- Existing IDs: 1, 2, 3
- Delete ID 2.
- List length becomes 2.
- Next generated ID becomes 3, causing a duplicate.

Fixed this by maintaining a separate counter:

```python
next_expense_id = 1

def create_expense(expense: ExpenseCreate):
    global next_expense_id

    expense_id = next_expense_id
    next_expense_id += 1
```

The counter is independent of the list length, so deleted IDs are not reused.

**Production limitation:** A module-level counter is suitable for this learning exercise, but it resets on application restart and is not safe for multiple workers or concurrent ID generation. Databases will provide persistent ID generation later.

## 6. PATCH: Missing Fields vs Explicit Null

Learned the difference between:

```python
exp.model_dump(exclude_unset=True)
```

and:

```python
exp.model_dump(exclude_none=True)
```

- `exclude_unset=True`: Excludes fields the client did not provide.
- `exclude_none=True`: Excludes fields whose values are `None`.

Example request:

```json
{
    "amount": 500
}
```

With `exclude_unset=True`:

```python
{"amount": 500}
```

Example request:

```json
{
    "amount": 500,
    "title": null
}
```

With `exclude_unset=True`:

```python
{"amount": 500, "title": None}
```

Important: `exclude_unset=True` preserves the distinction between an omitted field and an explicitly supplied `null`.

The current `ExpenseUpdate` model still permits explicit null values. This validation issue is pending and will be addressed after learning Pydantic validators.

## Day 14: Pydantic Validators, Pytest, and Regex Fundamentals

### 1. Pydantic Field Validators

Learned how to add custom validation and preprocessing to Pydantic models using `@field_validator`.

**Before validators**

- Use `mode="before"` to process raw input before Pydantic performs its normal type validation.
- Useful for cleaning or transforming incoming values.
- Example: removing a currency symbol and surrounding whitespace before converting an amount to a float.

**After validators**

- The default validator mode is `after`.
- Runs after Pydantic has validated and converted the field's type.
- Useful for normalizing or checking already validated values.

**Example concepts practised:**

- Removing leading and trailing whitespace from titles and categories using `.strip()`.
- Converting categories to lowercase using `.lower()`.
- Removing the `₹` symbol from string amounts before numeric conversion.
- Using `Field(gt=0)` to enforce a positive amount.
- Raising `ValueError` when custom validation fails.

### 2. Pydantic Validation Errors

- `ValidationError` is raised by Pydantic when model validation fails.
- `ValueError` is a built-in Python exception that can be raised inside a custom validator.
- Pydantic catches validator errors and reports them as a `ValidationError`.
- `model_validate()` validates a Python dictionary against a Pydantic model.
- `.errors()` returns structured validation error details.
- Error details include fields such as `loc`, `msg`, `type`, and `input`.

### 3. Testing with Pytest

Started using `pytest` for FastAPI-related tests.

Practised:

- Writing test functions whose names begin with `test_`.
- Using regular Python `assert` statements.
- Using `pytest.raises(ValidationError)` to verify expected validation failures.
- Inspecting validation details using `exc_info.value.errors()`.
- Checking that multiple invalid fields are reported.

Example:

```python
with pytest.raises(ValidationError) as exc_info:
    ExpenseCreate.model_validate(expense_data)

errors = exc_info.value.errors()
assert len(errors) == 3
```

Pytest can also run tests written using Python's `unittest` framework.

### 4. Python Regular Expressions (Regex)

Learned the fundamentals of the `re` module for pattern-based string validation.

**Raw strings**

- The `r` prefix creates a raw string literal.
- It prevents Python from interpreting most backslash escape sequences.
- `r"\d+"` and `"\\d+"` pass equivalent patterns to the regex engine.

**Regex functions practised**

- `re.fullmatch()` checks whether the entire input matches a pattern.
- `re.search()` searches for a matching portion of a string.
- `re.findall()` finds all matching occurrences.
- `re.sub()` replaces matching portions of a string.

**Character classes**

- `\d`: digit.
- `[0-9]`: digit from 0 to 9.
- `[a-z]`: lowercase English letter.
- `[A-Z]`: uppercase English letter.
- `[a-zA-Z]`: uppercase or lowercase English letter.

**Quantifiers and grouping**

- `+`: one or more occurrences.
- `*`: zero or more occurrences.
- `?`: zero or one occurrence.
- `{3}`: exactly three occurrences.
- `{2,3}`: between two and three occurrences.
- `|`: alternation (OR).
- `(...)`: groups regex elements together.
- `\.`: matches a literal dot.

### 5. Indian Number Grouping Regex Exercise

Practised building a regex to validate Indian-style comma grouping.

Examples accepted:

- `1500`
- `150000`
- `1,500`
- `15,000`
- `1,50,000`
- `10,00,000`
- `15,00,000`
- `12,34,56,789`

Examples rejected:

- `1,5,00`
- `1,,500`
- `12.50`

The grouped-number pattern:

```python
grouped = r"[0-9]{1,2}(,[0-9]{2})*,[0-9]{3}"
```

The ungrouped-number pattern:

```python
ungrouped = r"\d+"
```

Combined pattern:

```python
indian_number_pattern = rf"(?:{ungrouped}|{grouped})"
```

Validation function:

```python
import re

def is_valid_number(value):
    return bool(re.fullmatch(indian_number_pattern, value))
```

**Important:** This exercise validates the number's digit and comma grouping. Currency symbols, whitespace normalization, and decimal amounts have not yet been integrated.

### 6. Lessons to Remember

- `mode="before"` and `mode="after"` execute at different stages of Pydantic validation.
- `Field` constraints should be used for standard validation rules where appropriate.
- A `ValueError` raised inside a Pydantic validator becomes part of Pydantic's validation error.
- `re.fullmatch()` is useful when the entire input must follow a specific format.
- Raw strings make regex patterns easier to write and read.
- A regex should be built and tested incrementally rather than written as one complicated expression.

## Day 15: Database Fundamentals and SQL

### 1. Why Databases Are Needed

- Python in-memory lists store data temporarily while the application is running.
- Data stored only in memory is lost when the application restarts.
- Databases provide persistent storage.
- A relational database stores structured data in tables.

### 2. Relational Database Fundamentals

- A **table** represents a collection of related records.
- A **row** represents one complete record.
- A **column** represents an individual attribute or field.
- PostgreSQL is a relational database management system (RDBMS).
- SQL (Structured Query Language) is used to interact with relational databases.

### 3. Primary Keys

A primary key uniquely identifies each record in a table.

Important rules:

- Primary key values must be unique.
- Primary key values cannot be NULL.
- A table can have only one primary key constraint.
- A primary key can consist of one column or multiple columns.

Example:

```sql
CREATE TABLE expenses (
    id INTEGER PRIMARY KEY,
    title VARCHAR(100),
    amount NUMERIC(10, 2)
);
```

A separate `id` column is commonly used as a primary key because expense titles and amounts can repeat.

### 4. Foreign Keys

A foreign key establishes a relationship between two tables.

Example:

```sql
CREATE TABLE users (
    id INTEGER PRIMARY KEY,
    name VARCHAR(100)
);

CREATE TABLE expenses (
    id INTEGER PRIMARY KEY,
    title VARCHAR(100),
    user_id INTEGER REFERENCES users(id)
);
```

Key concepts:

- `users.id` is the referenced primary key.
- `expenses.user_id` is a foreign key.
- Multiple expenses can reference the same user.
- A foreign key prevents references to non-existent records.
- Foreign-key columns can contain repeated values.
- Foreign-key columns should use compatible data types with their referenced columns.

### 5. Composite Primary Keys

A composite primary key uses two or more columns together to uniquely identify a record.

Example:

```sql
CREATE TABLE employee_projects (
    employee_id INTEGER,
    project_id INTEGER,
    role VARCHAR(50),
    PRIMARY KEY (employee_id, project_id)
);
```

Important points:

- `employee_id` alone may not be unique.
- `project_id` alone may not be unique.
- Their combination can uniquely identify an employee-project assignment.
- If multiple roles per employee-project combination are allowed, the role can be included in the composite key.
- Another design option is to use a separate ID and enforce uniqueness with a UNIQUE constraint.

### 6. Foreign Key Deletion Strategies

Learned how foreign-key relationships affect deletion.

| Strategy | Behaviour |
|---|---|
| RESTRICT | Prevents deletion while dependent records exist. |
| CASCADE | Automatically deletes dependent records. |
| SET NULL | Sets the referencing foreign key to NULL. |

Example:

```sql
CREATE TABLE expenses (
    id SERIAL PRIMARY KEY,
    title VARCHAR(100),
    user_id INTEGER REFERENCES users(id)
        ON DELETE CASCADE
);
```

`SET NULL` requires the foreign-key column to allow NULL values.

PostgreSQL's default foreign-key deletion behaviour is NO ACTION.

### 7. SQL CRUD Operations

CRUD stands for Create, Read, Update and Delete.

**INSERT — Create records**

```sql
INSERT INTO expenses (title, amount, category)
VALUES ('Dinner', 350, 'Food');
```

Multiple records can be inserted in one statement:

```sql
INSERT INTO expenses (title, amount, category)
VALUES
    ('Dinner', 350, 'Food'),
    ('Petrol', 600, 'Travel'),
    ('Shopping', 1200, 'Personal');
```

**SELECT — Retrieve records**

```sql
SELECT * FROM expenses;

SELECT title, amount
FROM expenses;

SELECT *
FROM expenses
WHERE category = 'Food';
```

**WHERE conditions**

Practised comparison operators:

- `=` : Equal to
- `!=` : Not equal to
- `>` : Greater than
- `<` : Less than
- `>=` : Greater than or equal to
- `<=` : Less than or equal to

Also practised combining conditions using `AND` and `OR`.

Example:

```sql
SELECT *
FROM expenses
WHERE category = 'Food'
AND amount > 300;
```

**UPDATE — Modify records**

```sql
UPDATE expenses
SET amount = 400
WHERE id = 1;
```

Updating amounts using existing values:

```sql
UPDATE expenses
SET amount = amount * 1.10
WHERE category = 'Travel';
```

Important: Always use an appropriate WHERE condition when updating specific records. Without WHERE, every row is updated.

**DELETE — Remove records**

```sql
DELETE FROM expenses
WHERE id = 3;
```

Delete records based on conditions:

```sql
DELETE FROM expenses
WHERE amount <= 100;
```

Important: DELETE without WHERE removes all rows but keeps the table structure.

### 8. Sorting and Pagination

**ORDER BY**

Sort records using ASC or DESC.

```sql
SELECT *
FROM expenses
ORDER BY amount DESC;
```

- `ASC`: Ascending order (default).
- `DESC`: Descending order.

**LIMIT**

Restricts the number of returned records.

```sql
SELECT *
FROM expenses
ORDER BY amount DESC
LIMIT 3;
```

**OFFSET**

Skips a specified number of records.

```sql
SELECT *
FROM expenses
ORDER BY amount DESC
LIMIT 1 OFFSET 1;
```

This retrieves the second-highest expense when amounts are distinct.

Key distinction:

- LIMIT controls how many records are returned.
- OFFSET controls how many records are skipped.

### 9. Aggregate Function: COUNT

`COUNT(*)` returns the number of rows.

```sql
SELECT COUNT(*)
FROM expenses;
```

Using an alias:

```sql
SELECT COUNT(*) AS total_expenses
FROM expenses;
```

COUNT can also be combined with WHERE:

```sql
SELECT COUNT(*)
FROM expenses
WHERE category = 'Food';
```

# Day 16: PostgreSQL Fundamentals and Python Integration Using Psycopg

## 1. Local PostgreSQL Setup

Created a fresh local PostgreSQL database for the learning project.

- Database name: `expense_tracker_db`
- PostgreSQL user: `postgres`
- Host: `localhost`
- Default PostgreSQL port: `5432`

Kept this database separate from the NexusAI project and its NeonDB configuration.

## 2. Creating Tables Using DDL

Learned the difference between:

- **DDL (Data Definition Language):** Defines or changes database structure.
- **DML (Data Manipulation Language):** Inserts, updates, and deletes table records.

Common DDL commands:

- `CREATE`: Creates database objects such as tables.
- `ALTER`: Changes existing database structures.
- `DROP`: Removes database objects.

Created a `products` table:

```sql
CREATE TABLE products (
    id SERIAL PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    price NUMERIC(10, 2) NOT NULL CHECK (price > 0),
    quantity INTEGER NOT NULL CHECK (quantity >= 0) DEFAULT 0
);
```

## 3. SQL Data Types and Constraints

### Data types practised

| Data type | Purpose |
|---|---|
| INTEGER | Whole numbers |
| VARCHAR(100) | Text with a maximum of 100 characters |
| NUMERIC(10, 2) | Exact decimal values with 2 fractional digits |
| SERIAL | Auto-incrementing integer column backed by a sequence |

### Constraints practised

**PRIMARY KEY**

- Uniquely identifies each record.
- Does not allow duplicate values.
- Does not allow NULL values.
- A table has one primary key constraint, which can contain multiple columns.

**NOT NULL**

- Requires a value to be provided.
- Allows valid values such as zero.
- Does not independently enforce positive or non-negative values.

**CHECK**

Enforces a condition on column values.

Examples:

```sql
CHECK (price > 0)
CHECK (quantity >= 0)
```

**DEFAULT**

Provides a value when a column is omitted from an INSERT statement.

Example:

```sql
quantity INTEGER NOT NULL DEFAULT 0
```

Important distinction:

- Omitting `quantity` applies its default value.
- Explicitly inserting `NULL` violates `NOT NULL`.
- `DEFAULT` can also be specified explicitly in an INSERT statement.

Example:

```sql
INSERT INTO products (name, price, quantity)
VALUES
    ('Mechanical Keyboard', 2499.00, 5),
    ('Wireless Mouse', 799.50, DEFAULT);
```

## 4. Inspecting Table Metadata

Used PostgreSQL's `information_schema.columns` to inspect table definitions.

```sql
SELECT column_name, data_type, is_nullable, column_default
FROM information_schema.columns
WHERE table_name = 'products';
```

Observed:

- `SERIAL` is represented as an integer column with a sequence-based default (`nextval(...)`).
- Primary keys are automatically non-nullable.
- `NOT NULL` columns report `is_nullable = NO`.
- The quantity column reports its default as `0`.

Learned that PostgreSQL uses sequences to generate successive values for SERIAL columns.

## 5. Python Environment Configuration Using .env

Created a `.env` file to separate database configuration from application code.

Example:

```env
DB_HOST=localhost
DB_PORT=5432
DB_NAME=expense_tracker_db
DB_USER=postgres
DB_PASSWORD=your_actual_password
```

Installed the `python-dotenv` package:

```bash
python -m pip install python-dotenv
```

### Loading environment variables

```python
from dotenv import load_dotenv
import os

load_dotenv()

password = os.getenv("DB_PASSWORD")
db_host = os.getenv("DB_HOST")
db_name = os.getenv("DB_NAME")
db_port = os.getenv("DB_PORT")
db_user = os.getenv("DB_USER")
```

Important concepts:

- `.env` is a plain-text configuration file.
- Python does not automatically load `.env` files.
- `load_dotenv()` reads the file and loads its variables into the process environment.
- `os.getenv()` retrieves an environment variable.
- `os.getenv()` returns `None` when the requested variable is missing and no fallback is supplied.
- Environment variables are returned as strings by `os.getenv()`.

Added `.env` to `.gitignore` to prevent database credentials from being committed to GitHub.

A `.env.example` file can be committed with placeholder values.

## 6. Connecting Python to PostgreSQL Using Psycopg

Installed Psycopg 3:

```bash
python -m pip install "psycopg[binary]"
```

### Establishing a connection

```python
import psycopg

connection = psycopg.connect(
    host=db_host,
    port=db_port,
    dbname=db_name,
    user=db_user,
    password=password
)
```

Important concepts:

- `psycopg.connect()` establishes a connection with PostgreSQL.
- It returns a connection object when successful.
- It raises an exception if the connection fails.
- `dbname` is the parameter expected by Psycopg for the database name.

### Connection object vs Cursor object

**Connection object**

- Establishes and manages communication with PostgreSQL.
- Provides access to cursor creation and transaction management.

**Cursor object**

- Executes SQL statements through the connection.
- Retrieves query results.

Create a cursor:

```python
cursor = connection.cursor()
```

## 7. Executing SQL and Retrieving Records

### cursor.execute()

Executes an SQL statement.

```python
cursor.execute("SELECT * FROM products")
```

### cursor.fetchone()

Retrieves one available row.

```python
product = cursor.fetchone()
```

Returns `None` when no rows remain.

### cursor.fetchall()

Retrieves all remaining rows.

```python
products = cursor.fetchall()
```

Important: The cursor maintains its position in the result set. Calling `fetchone()` consumes a row, so a subsequent `fetchall()` returns only the remaining rows.

### Psycopg's default row structure

Psycopg returns rows as tuples by default.

Example:

```python
(
    1,
    'Mechanical Keyboard',
    Decimal('2499.00'),
    5
)
```

For a list of tuples:

```python
products[0][1]  # First product name
products[1][2]  # Second product price
```

The first index identifies the row, and the second identifies the column position.

Dictionary-style rows are also possible, but tuples are sufficient for the current learning exercise.

## 8. PostgreSQL NUMERIC and Python Decimal

Our PostgreSQL price column uses:

```sql
NUMERIC(10, 2)
```

Psycopg maps PostgreSQL NUMERIC values to Python's `Decimal` type by default.

Why this matters:

- `NUMERIC` supports exact decimal storage.
- Python `float` uses binary floating-point representation and can introduce precision differences.
- Python `Decimal` is useful for financial calculations requiring controlled decimal precision.

Example:

```python
0.1 + 0.2
# 0.30000000000000004
```

## 9. Parameterized SQL Queries

Learned why SQL queries should not be constructed by directly interpolating untrusted user input.

### Unsafe approach

```python
query = f"""
INSERT INTO products (name, price, quantity)
VALUES ('{product_name}', {product_price}, {product_quantity})
"""
```

Direct string interpolation can introduce SQL injection vulnerabilities.

### Safe approach: Parameterized queries

Psycopg uses `%s` placeholders for parameter binding.

```python
query = """
INSERT INTO products (name, price, quantity)
VALUES (%s, %s, %s)
"""

cursor.execute(
    query,
    (product_name, product_price, product_quantity)
)
```

Important points:

- SQL structure and input values are supplied separately.
- The second argument is a tuple of parameter values.
- Placeholder order must match the supplied parameter order.
- `%s` is used for strings, integers, and decimal values.
- Do not put quotes around `%s` placeholders.
- Psycopg safely binds the values rather than treating them as SQL commands.

Parameterized queries are an essential defence against SQL injection when handling user-provided values.

## 10. Database Transactions and Commit

Database operations such as INSERT are performed within transactions.

A transaction represents a unit of database work that can be committed or rolled back.

**Commit:**

```python
connection.commit()
```

Makes the transaction's changes permanent.

**Rollback:**

```python
connection.rollback()
```

Cancels uncommitted changes in the current transaction.

Learned that closing a connection with an uncommitted transaction causes PostgreSQL to roll back that transaction.

The practical INSERT operation used:

```python
cursor.execute(query, values)
connection.commit()
```

## 11. Practical Implementation and Results

Successfully completed the following exercises:

- Created a fresh local PostgreSQL database.
- Created a `products` table with a SERIAL primary key.
- Applied NOT NULL, CHECK, and DEFAULT constraints.
- Inserted products using pgAdmin.
- Retrieved records using SQL SELECT.
- Inspected table metadata.
- Configured database credentials using `.env`.
- Loaded environment variables using `python-dotenv`.
- Established a Python-to-PostgreSQL connection using Psycopg.
- Created a cursor and executed SELECT.
- Retrieved records using `fetchall()`.
- Successfully inserted a product using a parameterized query.
- Committed the INSERT transaction.
- Verified the inserted record in pgAdmin.

Example product inserted through Python:

```python
product_name = "Wireless Headphones"
product_price = 1999.50
product_quantity = 5
```

The insertion completed successfully and the record was visible in PostgreSQL.

# Day 17: PostgreSQL Transactions, Psycopg CRUD, Context Managers, and Project Structure

## 1. Database Transaction Error Handling

Learned how to handle database errors using Python exception handling and Psycopg.

### try, except, else, and finally

- `try`: Contains code that might raise an exception.
- `except`: Handles matching exceptions raised inside the `try` block.
- `else`: Executes only when the `try` block completes without an exception.
- `finally`: Executes whether an exception occurs or not; commonly used for resource cleanup.

### Handling Psycopg errors

Practised catching database exceptions using `psycopg.Error`.

```python
try:
    cursor.execute(query, parameters)
    connection.commit()

except psycopg.Error as error:
    print("Database error:", error)
    connection.rollback()

finally:
    cursor.close()
    connection.close()
```

Important concepts:

- `psycopg.Error` catches database-related exceptions raised by Psycopg.
- If `cursor.execute()` fails, execution moves to the matching `except` block.
- If `connection.commit()` is inside the `try` block, commit errors matching the exception handler can also be caught.
- An exception raised inside `else` is not caught by the preceding `except`.
- `finally` is useful for ensuring resource cleanup.
- Rollback is an attempt to cancel uncommitted changes after a transaction failure.

## 2. Understanding Transaction Boundaries

Learned how multiple SQL operations behave inside a transaction.

### Example: Multiple INSERT operations in one transaction

```python
try:
    cursor.execute(query_a, parameters_a)
    cursor.execute(query_b, parameters_b)

    connection.commit()

except psycopg.Error as error:
    print("Database error:", error)
    connection.rollback()
```

If the first INSERT succeeds but the second INSERT fails:

- The first INSERT has executed but is not committed.
- The second INSERT fails.
- Execution moves to the exception handler.
- `rollback()` cancels both uncommitted INSERT operations.

### Separate transactions

If Product A is inserted and committed in one transaction, and Product B is inserted in another transaction:

- Product A remains saved after its successful commit.
- If Product B fails, rolling back its transaction does not undo Product A.

### Key takeaway

A transaction groups database operations into a unit of work.

The atomicity principle means that a transaction's changes are committed together or rolled back together.

## 3. PostgreSQL Sequence Behaviour

Observed that PostgreSQL SERIAL-generated IDs can have gaps.

Example:

- A failed INSERT attempted to use ID 5.
- The transaction was rolled back.
- The next generated ID did not necessarily reuse 5.

Important:

- PostgreSQL sequences are not rolled back with the transaction.
- Deleting a record also does not reset the sequence.
- Consecutive IDs are not guaranteed.
- ID gaps are normal and should not be treated as errors.

## 4. SELECT Operations Using Psycopg

Learned to retrieve an individual product using a parameterized SELECT query.

```python
def get_product_by_id(cursor, product_id):
    query = """
    SELECT * FROM products
    WHERE id = %s
    """

    cursor.execute(query, (product_id,))
    product = cursor.fetchone()

    return product
```

### Handling missing records

- `fetchone()` returns a tuple when a matching record exists.
- `fetchone()` returns `None` when no matching record exists.
- A missing record does not raise a database exception.

Practised returning `None` from the database function and allowing the calling code to decide how to display a missing-record message.

## 5. UPDATE Operations Using Psycopg

Practised updating a product's price using a parameterized query.

```python
query = """
UPDATE products
SET price = %s
WHERE id = %s
"""

cursor.execute(query, (new_price, product_id))
affected_rows = cursor.rowcount
```

### Understanding cursor.rowcount

`cursor.rowcount` reports the number of rows affected by the last executed query.

| Result | Meaning |
|---|---|
| 1 | One matching row was updated |
| 0 | No matching row was updated |

Important:

- UPDATE does not raise an exception just because the specified ID does not exist.
- A valid UPDATE query can execute successfully while affecting zero rows.
- Use `rowcount` to detect whether a matching record was updated.
- Database constraint violations, such as a negative price when `CHECK (price > 0)` exists, raise database errors.

### Parameter order lesson

For this query:

```python
UPDATE products
SET price = %s
WHERE id = %s
```

The correct parameter order is:

```python
cursor.execute(query, (new_price, product_id))
```

The order of values must match the order of SQL placeholders.

A mismatch can cause the query to execute against unintended values or affect zero rows without raising an exception.

## 6. DELETE Operations Using Psycopg

Practised deleting products using a parameterized query.

```python
query = """
DELETE FROM products
WHERE id = %s
"""

cursor.execute(query, (product_id,))
affected_rows = cursor.rowcount
```

Important concepts:

- `rowcount == 1` means one record was deleted.
- `rowcount == 0` means no matching record was found.
- DELETE does not raise an exception simply because the specified ID does not exist.
- A DELETE query without a WHERE condition removes all records from the table.
- Capture `rowcount` immediately after executing the query.

## 7. Psycopg Context Managers

Learned how Python's `with` statement simplifies resource management.

### Cursor context manager

Previously:

```python
cursor = connection.cursor()

try:
    cursor.execute(query, parameters)
    product = cursor.fetchone()

finally:
    cursor.close()
```

Using a context manager:

```python
with connection.cursor() as cursor:
    cursor.execute(query, parameters)
    product = cursor.fetchone()
```

Important:

- Creates a cursor for the block.
- Automatically closes the cursor when the block exits.
- Does not close the database connection.

### Connection context manager

Psycopg also supports connection context managers.

```python
with psycopg.connect(...) as connection:
    with connection.cursor() as cursor:
        cursor.execute("SELECT * FROM products")
        products = cursor.fetchall()
```

The connection context manager:

- Commits the transaction when the block exits successfully.
- Rolls back the transaction if an exception occurs.
- Closes the connection when the block exits.

The cursor context manager independently handles cursor cleanup.

### Returning from inside a context manager

A return statement inside a `with` block still triggers the context manager's exit and cleanup behaviour.

## 8. Reusable Database Connection Function

Initially, connection configuration was repeated in database functions.

Created a reusable function:

```python
def get_connection():
    return psycopg.connect(
        host=db_host,
        port=db_port,
        user=db_user,
        password=password,
        dbname=db_name
    )
```

Database functions can now obtain a connection using:

```python
with get_connection() as connection:
    with connection.cursor() as cursor:
        cursor.execute(query, parameters)
```

Benefits:

- Avoids repeating connection configuration.
- Centralizes database connection creation.
- Makes database functions cleaner.
- Simplifies future configuration changes.

Environment variable values are read when the module executes the `os.getenv()` statements. Changes to `.env` during an already-running Python process do not automatically refresh those variables.

## 9. Separating Database Modules and Packages

Learned to organize database-related code into a dedicated Python package.

### Project structure

```text
fastapi-learning/
│
├── database/
│   ├── __init__.py
│   ├── connection.py
│   └── operations.py
│
├── test_db_connection.py
├── .env
└── .gitignore
```

### connection.py

Responsibilities:

- Import `load_dotenv`, `os`, and `psycopg`.
- Load environment variables.
- Read database configuration.
- Provide the reusable `get_connection()` function.

Implementation:

```python
from dotenv import load_dotenv
import os
import psycopg

load_dotenv()

db_host = os.getenv("DB_HOST")
db_port = os.getenv("DB_PORT")
db_name = os.getenv("DB_NAME")
db_user = os.getenv("DB_USER")
password = os.getenv("DB_PASSWORD")


def get_connection():
    return psycopg.connect(
        host=db_host,
        port=db_port,
        dbname=db_name,
        user=db_user,
        password=password
    )
```

### operations.py

Responsibilities:

- Import the reusable connection function.
- Contain reusable database CRUD functions.
- Keep SQL operations separate from connection configuration.

Used a relative import:

```python
from .connection import get_connection
```

The dot indicates that the module is being imported from the same package.

### __init__.py

Learned that `__init__.py` traditionally identifies a regular Python package and can expose selected functions through package-level imports.

Example:

```python
from .connection import get_connection
from .operations import get_product_by_id
from .operations import update_product_price
from .operations import delete_product_by_id
```

Now functions can be imported directly from the package:

```python
from database import get_connection, get_product_by_id
```

This avoids specifying the individual module path for every exposed function.

Modern Python also supports namespace packages without `__init__.py`; we are using an explicit regular package structure in this project.

## 10. Database Operations Module

Moved the database retrieval, update, and deletion functions into `database/operations.py`.

### SELECT

```python
def get_product_by_id(product_id):
    query = """
    SELECT * FROM products
    WHERE id = %s
    """

    with get_connection() as connection:
        with connection.cursor() as cursor:
            cursor.execute(query, (product_id,))
            product = cursor.fetchone()
            return product
```

### UPDATE

```python
def update_product_price(product_id, new_price):
    query = """
    UPDATE products
    SET price = %s
    WHERE id = %s
    """

    with get_connection() as connection:
        with connection.cursor() as cursor:
            cursor.execute(query, (new_price, product_id))
            affected_rows = cursor.rowcount

            if affected_rows == 0:
                return f"Product not found for product_id: {product_id}"

            return "Product Updated"
```

### DELETE

```python
def delete_product_by_id(product_id):
    query = """
    DELETE FROM products
    WHERE id = %s
    """

    with get_connection() as connection:
        with connection.cursor() as cursor:
            cursor.execute(query, (product_id,))
            affected_rows = cursor.rowcount

            if affected_rows == 0:
                return f"Product not found with product_id: {product_id}"

            return "Product deleted successfully"
```

The connection context manager handles transaction commit or rollback and connection closure. The cursor context manager handles cursor closure.

The INSERT operation was practised separately using a parameterized query and transaction commit. It has not yet been added to `operations.py`.

## 11. Practical Results

Successfully practised:

- Triggering a database constraint violation using a negative product price.
- Catching the error using `psycopg.Error`.
- Rolling back an unsuccessful transaction.
- Verifying that the failed product was not inserted.
- Understanding transaction boundaries with multiple INSERT operations.
- Retrieving existing and non-existing products.
- Updating existing products.
- Detecting missing products using `cursor.rowcount`.
- Handling CHECK constraint violations during UPDATE.
- Deleting existing products.
- Handling deletion requests for non-existing IDs.
- Using cursor and connection context managers.
- Creating a reusable database connection function.
- Moving database connection logic into `connection.py`.
- Moving SELECT, UPDATE, and DELETE functions into `operations.py`.
- Exposing functions through `database/__init__.py`.
- Importing database functions using package-level imports.

### Debugging lesson

During UPDATE implementation, the parameter order did not match the SQL placeholder order.

Incorrect:

```python
cursor.execute(query, (product_id, new_price))
```

Correct:

```python
cursor.execute(query, (new_price, product_id))
```

This demonstrated why checking SQL placeholder order and inspecting affected-row counts are important when debugging database operations.

# Day 18: Completing PostgreSQL CRUD Operations and Automated Database Testing

## 1. Completing the Database CRUD Module

Completed the reusable database CRUD module by adding the INSERT operation to `database/operations.py`.

The module now contains all four operations:

- `create_product()`
- `get_product_by_id()`
- `update_product_price()`
- `delete_product_by_id()`

The functions use the reusable `get_connection()` function and Psycopg context managers.

## 2. INSERT Operation and PostgreSQL RETURNING

Implemented product creation using a parameterized INSERT query.

```python
def create_product(product_name, product_price, product_quantity):
    query = """
        INSERT INTO products (name, price, quantity)
        VALUES (%s, %s, %s)
        RETURNING id
    """

    with get_connection() as connection:
        with connection.cursor() as cursor:
            cursor.execute(
                query,
                (product_name, product_price, product_quantity)
            )
            product_id = cursor.fetchone()[0]

    return product_id
```

### Understanding RETURNING

- PostgreSQL automatically generates the primary key because the `id` column uses `SERIAL`.
- `RETURNING id` asks PostgreSQL to return the generated ID after insertion.
- `cursor.fetchone()` retrieves the returned value as a tuple.
- `[0]` accesses the first element of that tuple.
- The function returns the generated product ID after the connection context manager exits successfully.

Example:

```python
product_id = create_product("Test Keyboard", 1500, 2)
print(product_id)
```

The function returned the newly generated ID, which was `9` during the exercise.

### Why RETURNING is safer than MAX(id) + 1

Avoid calculating the next ID manually using:

```sql
SELECT MAX(id) + 1 FROM products;
```

Reasons:

- Deleted records can leave gaps in IDs.
- Rolled-back INSERT transactions do not rewind PostgreSQL sequences.
- Concurrent operations can calculate the same next ID.

`RETURNING id` retrieves the actual ID generated by PostgreSQL for that INSERT.

## 3. Transaction Behaviour During INSERT

Verified successful and unsuccessful INSERT operations.

### Successful INSERT

- The parameterized INSERT query executes successfully.
- PostgreSQL returns the generated ID.
- The cursor context manager closes the cursor.
- The connection context manager commits the transaction and closes the connection.
- The function returns the generated ID.

### Failed INSERT

Tested inserting a product with a negative price.

PostgreSQL raised:

`psycopg.errors.CheckViolation`

The error occurred because the products table has:

```sql
CHECK (price > 0)
```

The connection context manager rolled back the failed transaction and closed the connection.

The exception propagated to the calling code, so the success return statement was not executed.

## 4. Organizing Database Tests

Created a separate `tests/` package to keep automated tests separate from database implementation code.

Project structure:

```text
fastapi-learning/
│
├── database/
│   ├── __init__.py
│   ├── connection.py
│   └── operations.py
│
├── tests/
│   ├── __init__.py
│   └── test_database.py
│
├── test_db_connection.py
├── .env
└── .gitignore
```

### Why separate tests from application code?

- `database/` contains reusable database implementation.
- `tests/` contains code that verifies database behaviour.
- This separation improves project organization and maintainability.

### Pytest test discovery

Pytest automatically discovers test files following patterns such as:

- `test_*.py`
- `*_test.py`

Test functions should begin with `test_`.

Executed tests using:

```bash
python -m pytest -v tests/test_database.py
```

Initially, running `pytest` directly produced:

`ModuleNotFoundError: No module named 'database'`

Running pytest through Python as a module resolved the import-path issue:

```bash
python -m pytest -v tests/test_database.py
```

This demonstrated the importance of the current working directory and Python's module search path when importing project packages.

## 5. Arrange–Act–Assert (AAA) Testing Pattern

Learned a common structure for writing automated tests.

1. **Arrange:** Prepare the data and conditions required for the test.
2. **Act:** Execute the function being tested.
3. **Assert:** Verify that the actual result matches the expected result.

Example:

```python
def test_get_product_by_id():
    product_id = 6

    product = get_product_by_id(product_id)

    assert product is not None
    assert product[1] == "Gaming Mouse"
```

The test checks both that a record exists and that the returned product has the expected name.

## 6. Positive and Negative Database Tests

Created tests for existing and non-existing products.

### Existing product

```python
def test_get_product_by_id():
    product_id = 6
    product = get_product_by_id(product_id)

    assert product is not None
    assert product[1] == "Gaming Mouse"
```

### Non-existing product

```python
def test_get_product_by_id_not_found():
    product_id = 9999
    product = get_product_by_id(product_id)

    assert product is None
```

Important observations:

- `fetchone()` returns a tuple when a matching record exists.
- `fetchone()` returns `None` when no matching record exists.
- A SELECT query returning no matching records is a valid database outcome, not a database exception.
- Psycopg returns tuples by default, so column values can be accessed using indexes.

For the products table:

| Index | Column |
|---|---|
| 0 | id |
| 1 | name |
| 2 | price |
| 3 | quantity |

## 7. Database Test Isolation and Cleanup

Learned why database tests should avoid modifying existing development records.

A test that repeatedly updates an existing product can permanently change its data.

A better approach is to create temporary records specifically for testing.

The test lifecycle:

1. Create a temporary product.
2. Capture its generated ID.
3. Perform the operation being tested.
4. Verify the result.
5. Delete the temporary product.

### Using finally for cleanup

```python
try:
    # Test operations
    pass

finally:
    # Cleanup operations
    pass
```

The `finally` block executes whether the preceding code succeeds or raises an exception.

This makes it useful for cleaning up temporary database records.

A cleanup operation should also check whether the temporary record was successfully created before attempting deletion:

```python
finally:
    if product_id is not None:
        delete_product_by_id(product_id)
```

Important: `finally` ensures that cleanup is attempted, but the cleanup operation itself can still fail.

## 8. Testing UPDATE Operations

Created an automated UPDATE test using a temporary product.

```python
from decimal import Decimal

def test_update_product_price():
    product_id = None

    try:
        product_id = create_product("Blade", 500.00, 8)

        message = update_product_price(product_id, 2500.00)
        assert message == "Product Updated"

        product = get_product_by_id(product_id)
        assert product[2] == Decimal("2500.00")

    finally:
        if product_id is not None:
            delete_product_by_id(product_id)
```

### What this test verifies

- A temporary product can be created.
- The generated product ID can be captured.
- The UPDATE operation returns the expected success message.
- The product's price is actually updated in PostgreSQL.
- The temporary product is deleted during cleanup.

### PostgreSQL NUMERIC and Python Decimal

The PostgreSQL price column uses `NUMERIC(10, 2)`.

Psycopg returns these values as Python `Decimal` objects by default.

Therefore, the test uses:

```python
from decimal import Decimal

assert product[2] == Decimal("2500.00")
```

This avoids comparing a database Decimal value against a Python float.

## 9. Results and Current Testing Progress

Successfully implemented and executed three database tests:

| Test | Expected behaviour | Result |
|---|---|---|
| `test_get_product_by_id` | Retrieve an existing product | Passed |
| `test_get_product_by_id_not_found` | Return `None` for a missing product | Passed |
| `test_update_product_price` | Update and verify price, then clean up | Passed |

### Concepts reinforced

- Pytest discovery and execution.
- Python package imports.
- AAA testing pattern.
- Positive and negative testing.
- Temporary database records.
- Test isolation and cleanup.
- `try` and `finally`.
- PostgreSQL `RETURNING id`.
- Python `Decimal` comparisons.


# Day 19: Pytest Fixtures and Database Test Cleanup

## 1. Completing Database CRUD Tests

Completed automated tests for the reusable PostgreSQL CRUD functions in `database/operations.py`.

The database test suite now covers:

- Retrieving an existing product.
- Handling a product ID that does not exist.
- Updating a product’s price and verifying the stored value.
- Creating a product and checking its generated ID and stored data.
- Rejecting product creation that violates a database constraint.
- Deleting a product and verifying that it no longer exists.
- Handling deletion requests for a non-existing product.

The tests use temporary product records where appropriate so they do not depend on or permanently modify existing development data.

## 2. Pytest Fixtures

A pytest fixture prepares resources or data that a test needs. A test requests a fixture by using the fixture’s name as a function parameter.

Fixtures are useful for repeated setup and cleanup logic, such as creating a temporary database record before a test and deleting it afterward.

### Fixture lifecycle

A fixture can use `yield` to separate setup from teardown:

1. Code before `yield` runs as setup.
2. The value supplied to `yield` is passed to the test.
3. The test body runs.
4. Code after `yield` runs as teardown.

If the test body fails after the fixture has yielded, pytest still resumes the fixture and runs its teardown. If fixture setup fails before reaching `yield`, the post-`yield` teardown does not run.

### Temporary product fixture

```python
@pytest.fixture
def temporary_product():
    product_id = create_product("Laptop Charger", 450.69, 40)

    yield product_id

    delete_product_by_id(product_id)
    assert get_product_by_id(product_id) is None


def test_temporary_product_exist(temporary_product):
    assert temporary_product is not None

    product = get_product_by_id(temporary_product)

    assert product is not None
    assert product[1] == "Laptop Charger"
```

The fixture creates a product, provides its generated ID to the test, then deletes the product and verifies that it is gone.

## 3. Fixture Scope and Test Isolation

Pytest fixtures have scopes that determine how often setup runs and when teardown occurs.

- `function` — once per test function; this is the default.
- `class` — once per test class.
- `module` — once per test module/file.
- `session` — once per pytest run.

For database tests that create or modify records, function scope is generally a good default because each test receives its own temporary record and cleanup runs after that test.

Broader scopes can reduce repeated setup, but they can also introduce shared-state dependencies between tests. Tests should remain independently runnable and should not rely on another test having run first.

## 4. Test Results

Ran the database tests using:

```bash
python -m pytest -v tests/test_database.py
```

Result:

```text
8 passed
```

# Day 20: Rebuilding a PostgreSQL-backed FastAPI CRUD API

### 1. Practice Goal

Rebuilt the Products API from memory to strengthen recall of the database layer, Pydantic models, route definitions, and HTTP status handling.

This was a code-review exercise in an online practice environment. The API was not executed against PostgreSQL, so this session did not verify live integration behaviour.

### 2. Database Operations

Practised reusable Psycopg functions for:

- Reading one product and returning a dictionary or `None`.
- Reading all products and returning a list of dictionaries.
- Creating a product with `INSERT ... RETURNING id`.
- Updating a product and checking `cursor.rowcount`.
- Deleting a product and checking `cursor.rowcount`.

Important: SQL placeholders and the values passed to `cursor.execute()` must be in the same order.

```python
query = "UPDATE products SET price = %s WHERE id = %s"
cursor.execute(query, (price, product_id))
```

# Day 21: Integrating PostgreSQL with FastAPI

## Goals
- Replace the in-memory expense list with PostgreSQL storage.
- Connect FastAPI endpoints to database operations.
- Verify the Expense API's CRUD operations.

## What I Learned
- How to use PostgreSQL as the persistent data store for a FastAPI application.
- How to separate database operations from route handlers.
- How to use parameterized SQL queries to pass values safely.
- How to use `RETURNING id` to retrieve the ID of a newly created record.
- How to use `cursor.rowcount` to check whether an `UPDATE` or `DELETE` affected a record.
- How to build a dynamic `UPDATE` query for PATCH requests using an allowlist of permitted fields.
- How to use `model_dump(exclude_unset=True)` to retrieve only the fields supplied in a PATCH request.
- How to return appropriate HTTP status codes for successful operations and missing records.

## Implementation
- Connected the FastAPI Expense API to PostgreSQL.
- Replaced in-memory storage with database-backed CRUD operations.
- Implemented database functions to:
  - Retrieve all expenses.
  - Retrieve an expense by ID.
  - Create an expense.
  - Replace an expense using PUT.
  - Partially update an expense using PATCH.
  - Delete an expense.
- Manually tested the API endpoints and verified their responses.

## Key Concepts

### Parameterized SQL
Used `%s` placeholders and passed values separately to `cursor.execute()` rather than inserting user input directly into SQL strings.

### PATCH Updates
Used `model_dump(exclude_unset=True)` to identify fields provided by the client. The database function updates only allowed fields.

### Database Transactions
Used the connection context manager to manage database operations and commit successful changes.

### Error Handling
- `404 Not Found` when an expense ID does not exist.
- `400 Bad Request` when a PATCH request contains no fields to update.
- `422 Unprocessable Entity` when request data fails validation.
- `204 No Content` after a successful DELETE.

## Challenges and Fixes
- Corrected the table name from `exepenses` to `expenses`.
- Removed the in-memory data store and connected the API to PostgreSQL.
- Kept database functions separate from FastAPI route handlers to make the code easier to maintain.


# Day 22 — Automated API Testing with pytest and FastAPI TestClient

## 1. Learning Objectives

- Test FastAPI endpoints automatically using `pytest`.
- Send requests to the API using FastAPI’s `TestClient`.
- Keep test data separate from development data.
- Use fixtures to prepare and clean up test data.
- Use `monkeypatch` to replace the database connection during tests.
- Verify successful responses and expected error responses.

## 2. FastAPI TestClient

`TestClient` lets us call FastAPI endpoints directly from our tests without starting a separate server.

```python
from fastapi.testclient import TestClient
from main import app

client = TestClient(app)
```

A test can make a request and inspect the response:

```python
def test_get_expenses():
    response = client.get("/expenses")

    assert response.status_code == 200
    assert isinstance(response.json(), list)
```

Useful response properties:

- `response.status_code` — the HTTP status code.
- `response.json()` — the response body parsed as Python data.

## 3. Use a Separate Test Database

Tests should not modify the development database or real application data.

A separate database was created for testing:

```env
DB_TEST_NAME=expense_test
```

The test database connection uses its own configuration. This keeps test data isolated from the development database.

## 4. Replacing the Database Connection with `monkeypatch`

`monkeypatch` is a pytest feature that temporarily replaces an object or function during a test.

In our tests, we replace the database connection used by the operations module with the test database connection:

```python
monkeypatch.setattr(
    operations,
    "get_connection",
    get_test_connection
)
```

This means database operations performed during the test use the test database instead of the development database.

The replacement applies during the test and is automatically undone by pytest afterward.

## 5. Pytest Fixtures

A fixture prepares the resources that a test needs.

Our fixture:

1. Uses the test database connection.
2. Creates test expenses.
3. Provides their IDs to the test.
4. Deletes the test expenses after the test finishes.

A fixture can provide its result to a test through its function argument:

```python
def test_get_expense_by_id(test_expenses):
    ...
```

Here, `test_expenses` is the fixture name. Pytest runs the fixture and passes its returned value into the test.

The fixture uses `yield` to separate setup from cleanup:

- Code before `yield` prepares the test data.
- The yielded value is made available to the test.
- Code after `yield` runs during cleanup.

## 6. Tests Implemented

The test suite covers the following API behavior:

### GET endpoints

- Retrieve all expenses.
- Retrieve an expense by ID.

### POST endpoint

- Create an expense successfully.
- Reject an invalid amount.
- Reject an invalid title.
- Reject an invalid category.

### DELETE endpoint

- Delete an expense successfully.
- Return `404` when trying to delete an expense that does not exist.
- Return `422` when the path parameter is not an integer.

### PATCH endpoint

- Update an expense successfully.
- Return `400` when the request body contains no fields to update.
- Return `404` when the requested expense does not exist.
- Return `422` when the path parameter is not an integer.

## 7. Important HTTP Status Codes

| Status code | Meaning | Example from our API |
|---|---|---|
| `200` | OK | A request succeeds |
| `201` | Created | An expense is created |
| `400` | Bad Request | PATCH request contains no fields to update |
| `404` | Not Found | Expense ID does not exist |
| `422` | Unprocessable Content | Path parameter or request data fails validation |

A `404` means the requested resource was not found. A `422` means the request could not pass validation.

## 8. Test Results

The automated test suite completed successfully:

```text
11 passed
```

The tests verify both successful API behavior and expected error responses.

## 9. Key Takeaways

- `TestClient` allows API endpoints to be tested without running a separate server.
- Tests should use a separate database to avoid changing development data.
- `monkeypatch` temporarily replaces the database connection used by the application.
- Fixtures help organize test setup and cleanup.
- Tests should verify status codes and response data, not just whether a request completes.
- Testing error cases is important because APIs must handle invalid input and missing resources predictably.

## 10. Next Step

Review the test fixture’s cleanup behavior, especially what happens if a test fails before reaching its assertions. Then continue improving the automated test suite.

# Day 23 — Improving API Test Cleanup

## Learning Goals

- Understand when pytest runs fixture teardown.
- Handle setup failures that occur before a fixture reaches `yield`.
- Ensure cleanup is attempted even when test assertions fail.
- Continue cleanup attempts if deleting one test record raises an exception.

## Key Concepts

### 1. Fixture Teardown with `yield`

A pytest fixture can use `yield` to provide a value to a test and separate setup from teardown.

- Code before `yield` performs fixture setup.
- The value passed to `yield` is provided to the test.
- Code after `yield` runs during teardown when the test finishes.
- If setup raises an exception before reaching `yield`, the code after `yield` does not run.

**Key takeaway:** Cleanup placed only after `yield` will not run if setup fails before the fixture reaches `yield`.

### 2. Tracking Partially Created Test Records

The fixture records each expense ID immediately after that expense is created successfully.

This prevents an expense created earlier in setup from being forgotten if a later expense creation fails before `yield`.

**Key takeaway:** Track each resource as soon as its creation succeeds, so cleanup can find resources created during partial setup.

### 3. Using `try/finally`

A `finally` block runs after the protected code finishes, including when an assertion fails.

The POST API test uses `finally` to attempt deletion of the newly created expense after its response data is available.

**Key takeaway:** Use `finally` when cleanup must be attempted regardless of whether the protected code succeeds or fails.

### 4. Handling Cleanup Errors Per Record

The fixture places `try/except` inside the cleanup loop.

If deleting one expense raises an exception, the exception is handled for that ID and the loop can continue attempting to delete the remaining records.

The exception is printed with the affected expense ID and error message.

**Important:** Catching the exception allows the loop to continue, but it does not guarantee that deletion succeeded.

## Implementation Summary

- Added a list to track successfully created fixture expense IDs.
- Added `try/finally` around fixture setup and teardown.
- Added per-expense exception handling inside the fixture cleanup loop.
- Updated the POST test to attempt cleanup even if its data assertions fail.

## Test Run

Ran the API tests using:

```powershell
py -m pytest -v test_main.py
```

**Test result:** The command was run, but the test output was not included in these notes. Add the reported pass/fail count here.

## Key Takeaways

- Fixture teardown after `yield` does not run if setup fails before reaching `yield`.
- Tracking created IDs immediately helps cleanup handle partial setup.
- `finally` ensures cleanup is attempted even when assertions fail.
- Handling cleanup errors per record allows later cleanup attempts to continue.
- An attempted deletion is not the same as a confirmed successful deletion.

## Next Step

Extract the cleanup logic into a helper and test that a simulated deletion failure does not prevent cleanup attempts for the remaining expense IDs.



# Day 24: Testing Cleanup When a Deletion Fails

## Learning Goals

- Understand how `monkeypatch` temporarily replaces a function during a test.
- Simulate a deletion failure without accessing or modifying the real database.
- Verify that cleanup continues after one deletion raises an exception.

## Key Concepts

### 1. `monkeypatch`

`monkeypatch` is a pytest fixture that temporarily replaces or modifies an attribute during a test.

```python
monkeypatch.setattr(object, "attribute_name", replacement)
```

This replaces the specified attribute with the replacement. Pytest restores the original attribute after the test finishes.

**Important:** Patch the name where the code under test looks it up.

### 2. Fake Functions

A fake function replaces a real operation so a test can control and observe its behavior.

For this exercise, `fake_delete` records each expense ID instead of deleting a database record. It raises an exception for ID `20` to simulate a deletion failure.

### 3. Testing Cleanup Continuation

The test calls:

```python
cleanup_expenses([10, 20, 30])
```

The fake deletion function behaves as follows:

1. ID `10` is recorded successfully.
2. ID `20` is recorded, then the fake function raises an exception.
3. The helper catches the exception and continues to ID `30`.

The assertion:

```python
assert attempted_ids == [10, 20, 30]
```

verifies that every ID was attempted, including the IDs after the simulated failure.

## Implementation Summary

- Extracted the deletion loop into `cleanup_expenses(expense_ids)`.
- Added per-expense exception handling inside the loop.
- Used `monkeypatch` to replace the test module’s `delete_expense` name with `fake_delete`.
- Kept the test independent of the real database by using a fake deletion function.
- Verified that a failure for one ID does not stop later cleanup attempts.

## Test Run

Command:

```powershell
py -m pytest -v test_main.py
```

Result: **12 passed in 5.64 seconds.**

## Key Takeaways

- `monkeypatch` temporarily replaces an attribute and restores it after the test.
- A fake function lets a test control and observe how code behaves.
- Patch the name where the code under test looks up the function.
- Exception handling inside a loop allows later iterations to continue after an individual failure.
- This test verifies that deletion was attempted; it does not prove that a real database deletion succeeded.

## Next Step

Begin ORM fundamentals and compare ORM-based database access with the direct SQL approach used in the Expense API.



# Day 25: ORM Fundamentals

## Learning Goals

- Understand what an ORM does and how it differs from direct SQL.
- Understand the mapping between ORM models and database tables.
- Distinguish creating a Python object from persisting it in the database.
- Review the role of transactions, `commit()`, and rollback.

## Key Concepts

### Object-Relational Mapper (ORM)

An ORM provides a way to work with database records through Python classes and objects. It generates SQL for database operations and maps query results back into Python objects.

An ORM does not eliminate SQL. Understanding SQL remains important for choosing appropriate operations and debugging database behavior.

### ORM Model Mapping

| Python | Database |
|---|---|
| Class | Table |
| Object (instance) | Row |
| Attribute | Column |

An ORM model describes the structure of a database table. An instance represents one record from that table.

### Creating an Object vs. Persisting It

Creating an ORM object creates an object in Python memory. It does not necessarily insert a row into the database.

The ORM must be instructed to persist pending changes. In SQLAlchemy, for example, this commonly involves adding the object to a session and committing the transaction. Exact APIs depend on the ORM.

### Transactions

- `commit()` persists the pending transaction.
- `rollback()` discards pending changes in the transaction.
- Uncommitted changes are not guaranteed to be saved.

A commit is not needed merely to read an object’s attributes. It is used to persist pending database changes.

### Direct SQL vs. ORM

With direct SQL, the application writes and executes SQL statements explicitly. With an ORM, the application uses model objects and ORM operations, and the ORM generates the corresponding SQL.

Both approaches ultimately perform database operations using SQL.

Example direct SQL query:

```sql
SELECT * FROM expenses
WHERE id = 5;
```

## Key Takeaways

- An ORM translates between Python objects and database operations.
- ORM models describe tables; model instances represent rows.
- Creating or changing a Python object is separate from persisting the change.
- SQL knowledge is still necessary when working with an ORM.
- ORM APIs vary, so examples using `add()` and `commit()` are conceptual until a specific ORM is selected.

## Next Step

Begin ORM integration by selecting and configuring the ORM for the Expense API, then create the first ORM model.



# Day 26: Completing SQLAlchemy ORM Integration

## Learning Goals

- Integrate SQLAlchemy ORM into the existing FastAPI Expense Management API.
- Configure the Engine, declarative Base, ORM model, Session factory, and FastAPI database dependency.
- Migrate all Expense CRUD endpoints from direct Psycopg SQL operations to SQLAlchemy ORM.
- Verify endpoint behaviour using the test database and automated tests.
- Remove obsolete direct-SQL modules from the active application after the migration.

## 1. SQLAlchemy Engine and Environment Configuration

Configured SQLAlchemy to connect to the local PostgreSQL database using the Psycopg 3 driver.

The database configuration is loaded from `.env` using `python-dotenv` and `os.getenv()`.

```python
import os
from dotenv import load_dotenv
from sqlalchemy import create_engine

load_dotenv()

DB_HOST = os.getenv("DB_HOST")
DB_USER = os.getenv("DB_USER")
DB_PASSWORD = os.getenv("DB_PASSWORD")
DB_NAME = os.getenv("DB_NAME")
DB_PORT = os.getenv("DB_PORT")

DATABASE_URL = (
    f"postgresql+psycopg://{DB_USER}:{DB_PASSWORD}"
    f"@{DB_HOST}:{DB_PORT}/{DB_NAME}"
)

engine = create_engine(DATABASE_URL)
```

Key concepts:

- `create_engine()` creates a SQLAlchemy Engine.
- The Engine is SQLAlchemy's central interface for database connectivity and connection pooling.
- Creating the Engine does not immediately establish a database connection; a connection is generally opened when database work is performed.
- `postgresql+psycopg` identifies PostgreSQL as the database and Psycopg 3 as the driver.
- Credentials are read from environment variables instead of being hardcoded in the source file.
- The `.env` file must remain excluded from Git.

## 2. Declarative Base and Expense ORM Model

Created a declarative Base:

```python
from sqlalchemy.orm import DeclarativeBase

class Base(DeclarativeBase):
    pass
```

Mapped the existing PostgreSQL `expenses` table to a Python class:

```python
from decimal import Decimal
from sqlalchemy import Numeric, Text
from sqlalchemy.orm import Mapped, mapped_column
from database.base import Base

class Expense(Base):
    __tablename__ = "expenses"

    id: Mapped[int] = mapped_column(primary_key=True)
    title: Mapped[str] = mapped_column(Text)
    amount: Mapped[Decimal] = mapped_column(Numeric)
    category: Mapped[str] = mapped_column(Text)
```

Mapping concepts:

| Python / SQLAlchemy | Database |
|---|---|
| `Expense` class | `expenses` table |
| An `Expense` instance | One row |
| `id`, `title`, `amount`, `category` attributes | Table columns |
| `__tablename__` | Name of the mapped table |

Additional points:

- `Mapped[...]` provides the mapped Python type annotation.
- `mapped_column()` configures a mapped column.
- `Numeric` is used for the amount column, with `Decimal` as the Python type.
- The model maps to the existing table; defining the class alone does not create or migrate the database table.

## 3. Session Factory

Configured a reusable Session factory bound to the Engine:

```python
from sqlalchemy.orm import sessionmaker
from database.engine import engine

SessionLocal = sessionmaker(bind=engine)
```

A Session is created by calling the factory:

```python
db = SessionLocal()
```

Responsibilities:

- The Engine manages database connectivity.
- The Session is the ORM interface used to execute ORM operations and manage a unit of work.
- `sessionmaker()` creates a configurable factory for Session instances.
- A Session should be used for one request/unit of work rather than shared globally across API requests.
- A Session must be closed after use.

## 4. FastAPI Database Dependency

Created a dependency that provides a Session to a route and closes it during cleanup:

```python
from database.session import SessionLocal

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
```

How it works:

1. FastAPI calls the dependency when a route requests `Depends(get_db)`.
2. The dependency creates a Session.
3. `yield db` provides that Session to the route.
4. After request handling, FastAPI resumes the dependency.
5. The `finally` block closes the Session.

This provides a separate request-scoped Session rather than sharing one global Session.

## 5. Pydantic Response Serialization from ORM Objects

Configured the response model to read values from object attributes:

```python
from pydantic import BaseModel, ConfigDict

class ExpenseResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    title: str
    amount: float
    category: str
```

`from_attributes=True` tells Pydantic that it can populate the response model by reading attributes from an object, rather than requiring a dictionary.

This is useful when a route returns a SQLAlchemy `Expense` instance.

## 6. ORM SELECT Queries

### Retrieve all expenses

```python
from sqlalchemy import select

@app.get("/expenses", response_model=list[ExpenseResponse])
def get_expenses(db: Session = Depends(get_db)):
    expense_list = db.scalars(select(Expense)).all()
    return expense_list
```

Mental model:

1. `select(Expense)` constructs a SELECT statement for Expense entities.
2. `db.scalars(...)` executes the statement through the Session and provides the selected ORM entities.
3. `.all()` collects the remaining results into a Python list.
4. If no records match, `.all()` returns an empty list (`[]`).

### Retrieve one expense by primary key

```python
@app.get("/expenses/{expense_id}", response_model=ExpenseResponse)
def get_expense(expense_id: int, db: Session = Depends(get_db)):
    expense = db.scalar(
        select(Expense).where(Expense.id == expense_id)
    )

    if expense is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Expense not found"
        )

    return expense
```

Key concepts:

- `where()` adds a filter to the SELECT statement.
- `Expense.id == expense_id` compares the mapped column with the path parameter.
- `db.scalar(...)` returns one scalar result, or `None` when no row matches.
- The path parameter is dynamic; the code does not hardcode a particular expense ID.

Also practised `db.get(Expense, expense_id)` to retrieve an ORM object by its primary key.

### `scalar()` vs. `scalars()`

- `db.scalar(...)` is used when one scalar result is expected.
- `db.scalars(...)` provides a sequence of scalar results, which can be collected using `.all()`.

## 7. Creating an Expense

```python
@app.post(
    "/expenses",
    status_code=status.HTTP_201_CREATED,
    response_model=ExpenseResponse
)
def create_exp(expense: ExpenseCreate, db: Session = Depends(get_db)):
    new_expense = Expense(**expense.model_dump())
    db.add(new_expense)
    db.commit()
    return new_expense
```

Concepts practised:

- `expense.model_dump()` produces a dictionary containing the validated request fields.
- `**` unpacks dictionary key-value pairs as keyword arguments.
- `Expense(**expense.model_dump())` constructs an ORM instance.
- `db.add()` adds the new instance to the Session; it does not by itself commit the row.
- `db.commit()` flushes pending changes and commits the transaction.
- The database generates the primary key, which SQLAlchemy makes available on the ORM instance after the flush/commit.

Important distinction:

- Creating a Python ORM object is not the same as inserting a database row.
- Adding an object to a Session is not the same as committing a transaction.
- `db.add()` does not return the generated ID; the ID is available on the object after persistence.

## 8. Replacing an Expense with PUT

```python
@app.put("/expenses/{expense_id}", response_model=ExpenseResponse)
def edit_expense(
    expense_id: int,
    exp: ExpenseCreate,
    db: Session = Depends(get_db)
):
    expense = db.get(Expense, expense_id)

    if not expense:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"expense not found for {expense_id}"
        )

    expense.title = exp.title
    expense.amount = exp.amount
    expense.category = exp.category

    db.commit()
    return expense
```

Concepts practised:

- `db.get(Expense, expense_id)` retrieves the row by primary key.
- If the record does not exist, the route returns `404 Not Found`.
- The existing ORM object's attributes are changed.
- SQLAlchemy tracks changes to ORM objects associated with the Session.
- `db.commit()` persists those changes.
- No extra `db.add()` is needed when modifying an object already loaded in the same Session.

The PUT request uses `ExpenseCreate`, so all required editable fields must be supplied.

## 9. Partially Updating an Expense with PATCH

The update model supports optional fields and rejects explicit null values using validation.

```python
class ExpenseUpdate(BaseModel):
    title: str | None = None
    amount: float | None = Field(default=None, gt=0)
    category: str | None = None

    @field_validator("title", "amount", "category", mode="before")
    @classmethod
    def reject_null(cls, value):
        if value is None:
            raise ValueError("Field cannot be null")
        return value
```

The model also validates and normalizes the supplied title, amount, and category.

PATCH route:

```python
@app.patch("/expenses/{expense_id}", response_model=ExpenseResponse)
def update_exp(
    exp: ExpenseUpdate,
    expense_id: int,
    db: Session = Depends(get_db)
):
    expense = db.get(Expense, expense_id)

    if not expense:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"expense not found for {expense_id}"
        )

    patched_exp = exp.model_dump(exclude_unset=True)

    if not patched_exp:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Please provide at least 1 field to update"
        )

    for attribute in patched_exp:
        setattr(expense, attribute, patched_exp[attribute])

    db.commit()
    return expense
```

Concepts practised:

- `model_dump(exclude_unset=True)` includes only fields supplied by the client.
- An empty dictionary means the client did not provide any fields to update.
- `setattr(object, attribute_name, value)` dynamically assigns an object's attribute.
- SQLAlchemy tracks the changed attributes on the loaded ORM instance.
- `db.commit()` persists the partial update.
- The loop over dictionary keys with `setattr(expense, attribute, patched_exp[attribute])` is valid Python. Iterating over `.items()` would be an alternative, not a required correction.

Expected error handling:

- Missing expense ID: `404 Not Found`.
- Empty PATCH body: `400 Bad Request`.
- Invalid request data, including invalid amount/title/category or explicit null: `422 Unprocessable Content`.
- Successful PATCH: `200 OK`.

## 10. Deleting an Expense

```python
@app.delete(
    "/expenses/{expense_id}",
    status_code=status.HTTP_204_NO_CONTENT
)
def delete_expense(expense_id: int, db: Session = Depends(get_db)):
    expense = db.get(Expense, expense_id)

    if not expense:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"expense not found for {expense_id}"
        )

    db.delete(expense)
    db.commit()
```

Concepts practised:

- `db.get()` retrieves the expense by primary key.
- A missing record produces `404 Not Found`.
- `db.delete(expense)` marks the ORM object for deletion in the Session.
- `db.commit()` flushes and commits the deletion.
- A successful deletion returns `204 No Content`.

Verified behaviour:

- Deleting an existing expense returns `204`.
- Deleting the same ID again returns `404`.
- Retrieving the deleted ID returns `404`.
- A non-integer path parameter is rejected with `422`.

## 11. Test Database and Dependency Overrides

The API tests use a separate PostgreSQL test database and a dedicated SQLAlchemy Session factory.

The test fixture overrides the application's database dependency:

```python
@pytest.fixture(autouse=True)
def override_dependencies():
    app.dependency_overrides[get_db] = get_test_db
    yield
    app.dependency_overrides.clear()
```

The test data fixture creates ORM objects using `TestSessionLocal`, commits them, and provides their generated IDs to the test. Its teardown retrieves and deletes those records, commits cleanup, and closes the Session.

Important concepts:

- `app.dependency_overrides` allows tests to replace a FastAPI dependency.
- The test routes therefore use the test database rather than the development database.
- `TestSessionLocal` creates Sessions bound to the test database Engine.
- `yield` separates fixture setup from teardown.
- `finally` ensures cleanup and Session closure are attempted even if a test fails.
- Tests should not rely on or modify development records.

The POST test also uses a separate cleanup Session to remove the record created by the API request.

## 12. Removing the Obsolete Direct-SQL Modules

After migrating all active Expense endpoints to SQLAlchemy ORM, the old direct-SQL modules were no longer used by the application.

Removed from the active `database/` package:

- `connection.py`
- `operations.py`

The old Psycopg implementation remains in the learning notes as a reference to the direct-SQL approach practised earlier.

The active database package now contains:

```text
database/
├── __init__.py
├── base.py
├── dependencies.py
├── engine.py
├── models.py
└── session.py
```

Also renamed the dependency module from `dependancies.py` to `dependencies.py` and updated imports.

This avoids keeping two competing database implementations in the active application.

## 13. Final Automated Test Results

Ran the complete test suite:

```powershell
pytest -v
```

Environment and result:

```text
platform win32 -- Python 3.12.6
pytest-9.2.0

collected 14 items

14 passed in 1.15s
```

No warnings were reported.

The 14 passing tests include:

- GET all expenses.
- GET expense by ID and missing-ID behaviour.
- Successful POST.
- POST validation failures for amount, title, and category.
- Successful DELETE, repeated DELETE returning 404, and invalid path parameter.
- Successful PATCH.
- Empty PATCH body returning 400.
- PATCH for a missing ID returning 404.
- PATCH with an invalid path parameter.
- Expense validation model tests.

PUT was also manually verified during the ORM migration. The displayed final automated suite does not include a dedicated PUT API test, so adding one is a useful future test-coverage improvement.

## 14. Day 26 Key Takeaways

- The Engine manages database connectivity; the Session manages ORM operations and a unit of work.
- A request-scoped Session should be closed after request handling.
- `select()` constructs a query; the Session executes it.
- `db.scalars(...).all()` retrieves multiple ORM entities.
- `db.scalar(...)` retrieves one scalar result or `None`.
- `db.get(Model, primary_key)` retrieves an object by primary key.
- `from_attributes=True` lets Pydantic serialize values from ORM object attributes.
- `db.add()` associates a new object with the Session.
- SQLAlchemy tracks attribute changes on ORM objects loaded in the Session.
- `db.delete()` marks an ORM object for deletion.
- `db.commit()` flushes pending changes and commits the transaction.
- `model_dump(exclude_unset=True)` supports partial updates.
- A separate test database and dependency override keep API tests isolated.
- The old Psycopg CRUD modules were removed from the active package after the ORM migration.

## Day 26 Completion Status

**Completed:** All six Expense API operations are implemented using SQLAlchemy ORM. The full automated test suite passes: **14 passed in 1.15 seconds, with no warnings**.

## Next Session

Review the completed ORM implementation and strengthen test coverage for endpoint scenarios currently verified only manually, particularly PUT and additional PATCH validation cases. Then continue with the next SQLAlchemy/database topic, one concept at a time.

# Day 27: SQLAlchemy Relationships and SQL Aggregation Practice

## Learning Goals

- Add a one-to-many relationship between users and expenses.
- Distinguish a database foreign key from an ORM relationship.
- Navigate related ORM objects in both directions.
- Understand default lazy loading.
- Consolidate Python dictionary aggregation and practise equivalent SQL aggregation patterns.

## 1. Automated Test Coverage

Continued strengthening the Expense API tests.

- Added a dedicated PUT test that updates an expense and verifies the returned and persisted values.
- Added a PATCH validation test for a negative amount.
- Verified that invalid PATCH input returns `422` and does not change the existing expense.
- Final reported test suite result: **16 passed**.

## 2. Database Relationship: User and Expense

The existing `expenses` table did not have a user relationship. Added a `users` table and connected existing expenses to a default user.

The database migration was performed in stages:

1. Created the `users` table.
2. Inserted a default user and retrieved its generated ID (`1`).
3. Added a nullable `user_id` column to `expenses`.
4. Updated existing expenses to reference the default user.
5. Changed `expenses.user_id` to `NOT NULL`.
6. Added a foreign-key constraint referencing `users.id`.

The staged migration allowed existing expense rows to receive a valid user reference before the column was made non-nullable.

## 3. ForeignKey vs. relationship()

- `ForeignKey("users.id")` describes the database-level reference.
- `relationship()` provides Python-level object navigation between related ORM instances.
- `back_populates` connects the two corresponding relationship attributes.

A foreign key enforces referential integrity in the database. An ORM relationship makes it convenient to navigate from one mapped object to another.

## 4. SQLAlchemy Models

Updated `database/models.py` with the `User` and `Expense` models:

```python
from sqlalchemy import ForeignKey, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship
from database.base import Base


class Expense(Base):
    __tablename__ = "expenses"

    id: Mapped[int] = mapped_column(primary_key=True)
    title: Mapped[str] = mapped_column(Text)
    amount: Mapped[Decimal] = mapped_column(Numeric)
    category: Mapped[str] = mapped_column(Text)
    user_id: Mapped[int] = mapped_column(ForeignKey("users.id"))

    user: Mapped["User"] = relationship(back_populates="expenses")


class User(Base):
    __tablename__ = "users"

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(Text, nullable=False)

    expenses: Mapped[list["Expense"]] = relationship(
        back_populates="user"
    )
```

Relationship directions:

- `Expense.user` navigates from one expense to its associated user.
- `User.expenses` navigates from one user to the collection of associated expenses.
- `back_populates` links these two attributes.

This is a one-to-many relationship: one user can have multiple expenses, while each expense references one user.

## 5. Verifying Relationship Navigation

Used a SQLAlchemy Session to retrieve the default user and inspect related expenses:

```python
from database.session import SessionLocal
from database.models import User

db = SessionLocal()

try:
    user = db.get(User, 1)
    print(user.name)
    print(user.expenses)

    for expense in user.expenses:
        print(expense.title, expense.amount, expense.category)
        print(expense.user.name)
finally:
    db.close()
```

Verified both directions:

- `user.expenses` returned the user's Expense objects.
- `expense.user.name` returned the associated user's name.

A separate script was run as a module using `python -m tests.test_relationship`. This required `tests/__init__.py` so the test directory could be imported as a package. Running the file directly did not resolve project-root imports in the same way.

## 6. Default Lazy Loading

The relationship used SQLAlchemy's default lazy-loading behaviour. When `user.expenses` is accessed and the collection has not already been loaded, SQLAlchemy issues a query to retrieve the related expenses.

The practical observation was that retrieving the User object did not require manually writing a second query in the script. Accessing the relationship attribute caused SQLAlchemy to load the collection.

## 7. Adding a Related Expense Through the Relationship

Practised appending a new Expense object to a user's relationship collection:

```python
user.expenses.append(
    Expense(
        title="Lunch",
        amount=250,
        category="food"
    )
)

db.commit()
```

The relationship allows SQLAlchemy to associate the new Expense with that User. On persistence, SQLAlchemy populates the corresponding `user_id` foreign-key value.

## 8. Python Aggregation Practice

Completed five independent coding challenges using loops and dictionaries.

### Challenge 1: Aggregate amounts by category

Calculated total amount per category. Practised initializing an accumulator outside the loop, updating existing totals, initializing new keys, and naturally returning `{}` for empty input.

### Challenge 2: Aggregate salaries by department

Calculated total salary per department using dictionary-based grouping and aggregation.

### Challenge 3: Filter employees before aggregation

Calculated department salary totals using only employees whose salary met a minimum threshold. Practised `continue` and distinguished filtering individual records before aggregation from filtering aggregated department totals afterward.

### Challenge 4: Nested dictionary aggregation

Calculated `total_salary` and `employee_count` for each department. Practised nested dictionary access, updating values, and initializing a new department's count to `1`.

Also reviewed that dictionary access with `[]` raises `KeyError` for a missing key, while `.get()` returns `None` by default.

### Challenge 5: Filtered nested aggregation with maximum tracking

Implemented a one-pass summary for qualifying employees, tracking `total_salary`, `employee_count`, and `highest_salary`.

Practised filtering before aggregation, grouping by department, maintaining multiple metrics, and updating the stored maximum only when a new salary is greater.

The solutions used loops and dictionaries without mutating the original input records or using external libraries.

## 9. SQL Aggregation Practice

Connected Python aggregation patterns to SQL aggregate functions.

| SQL feature | Purpose practised |
|---|---|
| `GROUP BY` | Group rows by department |
| `SUM()` | Calculate total salary |
| `COUNT()` | Count qualifying employees |
| `MAX()` | Find the highest salary |
| `AVG()` | Calculate average salary |
| `WHERE` | Filter individual employee rows before grouping |
| `HAVING` | Filter groups after aggregation |
| `ORDER BY` | Sort the grouped result |

### Department-wise summary

```sql
SELECT
    department,
    SUM(salary) AS total_salary,
    COUNT(id) AS employee_count,
    MAX(salary) AS highest_salary
FROM employees
GROUP BY department;
```

### WHERE and HAVING together

Requirement: consider employees earning at least ₹45,000, then keep departments whose combined salary is greater than ₹100,000.

```sql
SELECT
    department,
    SUM(salary) AS total_salary
FROM employees
WHERE salary >= 45000
GROUP BY department
HAVING SUM(salary) > 100000;
```

- `WHERE` filters individual employee rows before grouping.
- `HAVING` filters department groups after aggregation.

### Multiple aggregate functions and sorting

Requirement:
- Consider employees earning at least ₹40,000.
- Group qualifying employees by department.
- Keep departments with at least two qualifying employees.
- Return average salary, highest salary, and employee count.
- Sort by average salary in descending order.

```sql
SELECT
    department,
    AVG(salary) AS average_salary,
    MAX(salary) AS highest_salary,
    COUNT(id) AS employee_count
FROM employees
WHERE salary >= 40000
GROUP BY department
HAVING COUNT(id) >= 2
ORDER BY average_salary DESC;
```

The query was reviewed and corrected to put `ORDER BY` after `HAVING` and to sort by the aggregated `average_salary`, rather than individual employee salary.

These were query-writing and reasoning exercises; the notes do not record execution against a live `employees` table.

## 10. SQL Logical Processing Order

Reviewed the logical order of the main SQL clauses:

1. `FROM`
2. `WHERE`
3. `GROUP BY`
4. `HAVING`
5. `SELECT`
6. `ORDER BY`

This order helps explain why `WHERE` filters source rows before aggregation and `HAVING` filters the groups produced by `GROUP BY`.

## Day 27 Key Takeaways

- A database foreign key and an ORM relationship are related but serve different purposes.
- `ForeignKey` describes the database reference; `relationship()` enables Python object navigation.
- `back_populates` connects inverse relationship attributes.
- A one-to-many relationship allows one User to access multiple Expense objects.
- Accessing a default lazy-loaded relationship can trigger a database query.
- A related object can be associated through the relationship collection, with SQLAlchemy managing the foreign-key value.
- Python aggregation can calculate multiple metrics in one pass using nested dictionaries.
- Filtering individual records before aggregation differs from filtering groups after aggregation.
- SQL `GROUP BY` is the database equivalent of grouping records by a key.
- `WHERE` filters rows; `HAVING` filters aggregated groups.
- `SUM()`, `COUNT()`, `MAX()`, and `AVG()` calculate common group statistics.
- `ORDER BY` sorts the final result and belongs after `HAVING`.

## Day 27 Completion Status

**Completed:** SQLAlchemy one-to-many relationship setup and verification, Python aggregation practice, and SQL aggregation query-writing practice. The final reported API test suite result was **16 passed**.

# Day 27 Follow-up: SQLAlchemy Relationship Integration and Debugging

## Learning Goal

Complete the User–Expense relationship integration by ensuring that newly created expenses are associated with a valid user.

Also ensure that the test database schema matches the SQLAlchemy models.

## 1. Database Schema Synchronization

After adding the `user_id` column and relationship to the SQLAlchemy Expense model, the API tests started failing.

The important error was:

```text
psycopg.errors.UndefinedColumn:
column "user_id" of relation "expenses" does not exist
```

The traceback showed that the failing operation was using the `expense_test` database.

### Root Cause

The SQLAlchemy model expected an `expenses.user_id` column, but the separate test database still had the old table structure.

The development database and test database had different schemas.

### Fix

Applied the required migration to the `expense_test` database:

1. Created the `users` table if it did not exist.
2. Inserted a default user if the table was empty.
3. Added the `user_id` column to `expenses`.
4. Assigned existing expenses to the default user.
5. Made `user_id` non-nullable.
6. Added the foreign-key constraint referencing `users.id`.

### Key Lesson

A separate test database must have a schema compatible with the application's SQLAlchemy models.

Changing the development database does not automatically update the test database.

Both databases must be migrated independently unless a migration system is configured to manage them.

## 2. Associating Test Expenses with a User

After migrating the test database, the test fixture needed to create expenses with a valid user relationship.

Previously:

```python
expense1 = Expense(
    title="Test coffee",
    amount=120,
    category="Food"
)
```

This was no longer sufficient because `expenses.user_id` was mandatory.

Updated the fixture to retrieve the default user:

```python
user = session.get(User, 1)
```

Then associated the user through the ORM relationship:

```python
expense1 = Expense(
    title="Test coffee",
    amount=120,
    category="Food",
    user=user
)

expense2 = Expense(
    title="Test book",
    amount=450,
    category="Education",
    user=user
)
```

SQLAlchemy uses the relationship to manage the corresponding foreign-key value.

### Important Distinction

These are two different ways of expressing the association:

```python
expense.user = user
```

```python
expense.user_id = user.id
```

The first uses the ORM relationship and the second assigns the foreign-key value directly.

For this exercise, we used the relationship approach.

## 3. Understanding the POST Endpoint Failure

After fixing the test fixture, the POST endpoint still failed.

The database error was:

```text
null value in column "user_id"
violates not-null constraint
```

The original endpoint was:

```python
new_expense = Expense(**expense.model_dump())
db.add(new_expense)
db.commit()
```

The `ExpenseCreate` request model did not contain a user field.

Consequently, the new Expense object had no associated user, and SQLAlchemy attempted to insert a NULL `user_id`.

## 4. Assigning Ownership Inside the Backend

The client should provide expense details, while the backend determines the associated user.

The request model remains:

```python
class ExpenseCreate(BaseModel):
    title: str
    amount: float = Field(gt=0)
    category: str
```

The client does not send `user_id` or a User object.

Updated POST endpoint:

```python
@app.post(
    "/expenses",
    status_code=status.HTTP_201_CREATED,
    response_model=ExpenseResponse
)
def create_exp(
    expense: ExpenseCreate,
    db: Session = Depends(get_db)
):
    user = db.get(User, 1)

    if user is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User not found"
        )

    new_expense = Expense(**expense.model_dump())
    new_expense.user = user

    db.add(new_expense)
    db.commit()

    return new_expense
```

### Execution Flow

1. FastAPI validates the incoming expense using `ExpenseCreate`.
2. `db.get(User, 1)` retrieves the default user.
3. If the user does not exist, the endpoint raises HTTP 404.
4. `Expense(**expense.model_dump())` creates a new ORM object.
5. `new_expense.user = user` establishes the ORM relationship.
6. `db.add(new_expense)` associates the new object with the Session.
7. `db.commit()` persists the expense and its foreign-key relationship.
8. The ORM object is returned and serialized through `ExpenseResponse`.

### Important Concepts

**Why retrieve the User in the endpoint?**

The backend is responsible for determining ownership. The client should not be able to arbitrarily assign an expense to a different user by supplying an ownership field.

**Why use `new_expense.user = user`?**

It assigns the related User ORM object. SQLAlchemy manages the corresponding foreign-key value.

**Why check for `None`?**

`db.get()` returns `None` when the requested primary key does not exist. The endpoint must handle this case before attempting to associate the user.

**Current limitation:** User ID `1` is hardcoded as the default user for this learning project. This is not an authentication or multi-user authorization implementation. In a production application, ownership would normally come from the authenticated user's identity.

## 5. Debugging Lessons

This exercise reinforced several important backend concepts:

- A development database and a test database can have different schemas.
- ORM models and actual PostgreSQL table structures must remain synchronized.
- A non-nullable foreign key must receive a valid value before insertion.
- SQLAlchemy relationships can manage foreign-key assignments.
- Request models should contain client-controlled fields, not automatically include every database column.
- Backend code should manage server-controlled ownership fields.
- A database integrity error can be caused by application logic even when the test fixture is correct.
- Fixing the first database error can expose a second independent issue.

## 6. Final Test Result

After migrating the test database, updating the fixture, and correcting the POST endpoint:

```text
16 passed
```

All 16 reported API tests passed.

The expense creation test now verifies successful creation without requiring the client to supply a user field.

## Day 27 Follow-up Completion Status

**Completed:** Test database schema synchronization, test fixture relationship assignment, backend-managed user association, missing-user handling, and successful execution of all 16 reported tests.

---

# Day 28: Introduction to LLM and Neural Network Fundamentals

## Learning Goals

- Understand what a Large Language Model is.
- Understand how an LLM generates text.
- Distinguish tokenization, training, and inference.
- Introduce parameters, weights, and bias.
- Understand the basic calculation performed by an artificial neuron.

## 1. What Is an LLM?

An LLM (Large Language Model) is a neural network trained on large amounts of data to learn patterns in language and generate contextually relevant outputs.

The model learns patterns from training data and uses its learned parameters to generate responses.

## 2. Next-Token Prediction

An LLM generates text by predicting the next token based on the context it has received.

Simplified process:

1. The model receives an input.
2. It processes the available context.
3. It predicts a probability distribution over possible next tokens.
4. A token is selected.
5. The selected token is added to the context.
6. The process repeats until generation stops.

This is called autoregressive generation.

## 3. Tokenization

Tokenization converts input text into tokens.

The tokenizer maps those tokens to numerical token IDs that the model can process.

Basic distinction:

- Text: Human-readable input.
- Tokens: Units produced by the tokenizer.
- Token IDs: Numerical identifiers assigned to tokens.

Neural networks operate on numerical representations rather than directly processing ordinary text characters.

Token IDs and embeddings are different concepts. Token IDs identify tokens; embedding layers map those IDs to learned numerical vectors.

## 4. Training vs. Inference

### Training

During training:

- The model processes training examples.
- It calculates predictions.
- Its predictions are compared against expected targets.
- Model parameters are adjusted to improve predictions.

### Inference

During inference:

- The trained model receives new input.
- It uses its learned parameters to calculate predictions.
- It generates output based on the supplied context.

An API request to an already trained GPT model is an example of inference, not model training.

## 5. Model Parameters

A parameter is a learned numerical value inside a model that influences its calculations and outputs.

Introduced a simplified formula:

```text
y = w * x + b
```

Where:

- `x` is the input.
- `w` is the weight.
- `b` is the bias.
- `y` is the calculated output.

Weights and biases are common types of model parameters.

During training, the model learns suitable parameter values. During inference, it uses those learned values.

### Exercise Practised

Given:

```text
x = 4
w = 2
b = 3
```

Calculation:

```text
y = (2 * 4) + 3
y = 11
```

When the weight changes to `5`:

```text
y = (5 * 4) + 3
y = 23
```

The exercise demonstrated that changing a parameter can change the output.

## 6. Weights

A weight controls how an input contributes to a calculation.

For a simplified neuron with two inputs:

```text
y = (x1 * w1) + (x2 * w2)
```

Example:

```text
x1 = 4
x2 = 6

w1 = 2
w2 = 3
```

Calculation:

```text
y = (4 * 2) + (6 * 3)
y = 8 + 18
y = 26
```

When `w1` changes from `2` to `4`:

```text
y = (4 * 4) + (6 * 3)
y = 16 + 18
y = 34
```

### Negative Weights

A negative weight produces a negative contribution in this simplified weighted-sum calculation.

Example:

```text
x1 = 5
w1 = -2

x2 = 4
w2 = 3
```

Calculation:

```text
y = (5 * -2) + (4 * 3)
y = -10 + 12
y = 2
```

A negative weight does not mean the input itself is negative. It means its contribution to the weighted sum is negative.

## 7. Bias

Bias is an additional learned parameter added to the weighted sum.

Simplified formula:

```text
y = (x * w) + b
```

Example:

```text
x = 6
w = 4
b = 3
```

Calculation:

```text
y = (6 * 4) + 3
y = 27
```

When bias changes to `-2`:

```text
y = (6 * 4) - 2
y = 22
```

When the input is zero:

```text
y = (0 * 4) + 3
y = 3
```

Bias shifts the calculated result independently of the input contribution.

## 8. Basic Artificial Neuron Calculation

Introduced a simplified neuron that combines multiple weighted inputs and a bias.

Formula:

\[
y = \sum_{i=1}^{n}(x_iw_i)+b
\]

Where:

- \(x_i\) represents an input.
- \(w_i\) represents its corresponding weight.
- \(b\) represents the bias.
- \(y\) is the weighted-sum output.

### Exercise 1

```text
x1 = 2, w1 = 3
x2 = 4, w2 = 2
bias = 1
```

Calculation:

```text
y = (2 * 3) + (4 * 2) + 1
y = 6 + 8 + 1
y = 15
```

### Exercise 2: Change One Weight

Changed the second weight from `2` to `4`.

```text
y = (2 * 3) + (4 * 4) + 1
y = 6 + 16 + 1
y = 23
```

This demonstrated how changing one weight changes the contribution of its corresponding input.

### Exercise 3: Multiple Inputs and Negative Weight

```text
x1 = 2, w1 = 4
x2 = 3, w2 = -2
x3 = 5, w3 = 1
bias = 3
```

Calculation:

```text
y = (2 * 4) + (3 * -2) + (5 * 1) + 3

y = 8 - 6 + 5 + 3

y = 10
```

The exercise reinforced:

- Each input is multiplied by its corresponding weight.
- Negative weights contribute negative values.
- The weighted contributions are added together.
- Bias is added to the final weighted sum.

## 9. Concepts to Remember

- Parameters are learned numerical values in a model.
- Weights control input contributions in a weighted calculation.
- Bias is an additive parameter.
- A simplified artificial neuron calculates a weighted sum and adds bias.
- Changing weights or bias can change the output.
- Training adjusts model parameters.
- Inference uses learned parameters to generate predictions.
- Token IDs and embedding vectors are separate concepts.

## Day 28 Completion Status

**Completed:** Introduction to LLMs, next-token prediction, tokenization, training vs. inference, parameters, weights, bias, and independent weighted-sum exercises.

The basic neuron calculation is understood at an introductory level. More advanced neural network operations have not yet been covered.


---

# Day 29: Neurons and Activation Functions

## Learning Goals

- Revise parameters, weights, and bias.
- Understand the calculation performed by a basic artificial neuron.
- Understand why activation functions are needed.
- Introduce ReLU, Sigmoid, and Tanh.
- Distinguish a weighted sum from the final activated output.

## 1. Revision: Parameters, Weights, and Bias

Revisited the concepts introduced on Day 28.

A **parameter** is a learned numerical value inside a model that influences its calculations and outputs.

Weights and biases are common types of model parameters.

Simplified neuron formula:

```text
y = (x * w) + b
```

Where:

- `x` is the input.
- `w` is the weight.
- `b` is the bias.
- `y` is the calculated weighted sum.

Key points:

- A weight controls the contribution of its corresponding input.
- A negative weight produces a negative contribution in the simplified calculation.
- Bias is added independently of the input contribution.
- Training adjusts model parameters; inference uses the learned values.

## 2. Revisiting the Artificial Neuron

A neuron can receive multiple inputs, multiply each input by its corresponding weight, add the contributions, and include a bias.

Formula:

\[
z = \sum_{i=1}^{n}(x_iw_i)+b
\]

Example:

```text
x1 = 2, w1 = 3
x2 = 4, w2 = 2
bias = 1
```

Calculation:

```text
z = (2 * 3) + (4 * 2) + 1
z = 6 + 8 + 1
z = 15
```

The weighted sum is `15`.

An important distinction introduced during this lesson:

- `z` represents the weighted sum before activation.
- The activation function receives `z` and calculates the neuron's activated output.

## 3. Why Activation Functions Are Needed

A weighted sum alone is a linear calculation.

If a neural network only stacked linear calculations without introducing a nonlinear operation, the overall computation would still be equivalent to a linear transformation.

Activation functions introduce nonlinearity, allowing neural networks to learn more complex patterns and relationships.

Conceptual flow:

```text
Inputs
   |
   v
Multiply inputs by weights
   |
   v
Add weighted contributions and bias
   |
   v
Weighted sum (z)
   |
   v
Activation function
   |
   v
Activated output
```

General formula:

\[
a = f(z)
\]

Where:

- `z` is the weighted sum.
- `f` is the activation function.
- `a` is the activated output.

## 4. ReLU Activation Function

ReLU stands for Rectified Linear Unit.

Formula:

\[
f(z) = \max(0,z)
\]

Behaviour:

- If the input is positive, ReLU returns the same value.
- If the input is negative, ReLU returns zero.
- If the input is zero, ReLU returns zero.

Examples:

| Input | ReLU output |
|---:|---:|
| 8 | 8 |
| 3 | 3 |
| 0 | 0 |
| -4 | 0 |
| -9 | 0 |

ReLU is commonly used in hidden layers of neural networks.

## 5. Sigmoid Activation Function

Sigmoid converts an input into a value between 0 and 1.

Formula:

\[
f(z) = \frac{1}{1+e^{-z}}
\]

Important behaviour:

- Large positive inputs produce values close to 1.
- Large negative inputs produce values close to 0.
- An input of zero produces 0.5.
- The output is strictly between 0 and 1.

Sigmoid is useful when a model needs a single output interpreted as a probability, such as a binary classification score.

The output should not automatically be treated as a calibrated probability without considering model training and calibration.

## 6. Tanh Activation Function

Tanh is the hyperbolic tangent activation function.

Formula:

\[
f(z) = \tanh(z)
\]

Its output is between -1 and 1.

Important behaviour:

- Large positive inputs approach 1.
- Large negative inputs approach -1.
- An input of zero produces 0.

Unlike Sigmoid, Tanh has an output range centred around zero.

## 7. Comparing Activation Functions

| Function | Output range | Basic behaviour |
|---|---|---|
| ReLU | 0 to positive infinity | Negative inputs become zero; positive inputs remain unchanged |
| Sigmoid | 0 to 1 | Compresses inputs into a range between zero and one |
| Tanh | -1 to 1 | Compresses inputs into a range centred around zero |

The three functions behave differently even when they receive the same weighted sum.

## 8. Important Concepts to Remember

- A neuron first calculates a weighted sum and adds bias.
- The weighted sum is commonly represented by `z`.
- An activation function transforms `z` into an activated output.
- Activation functions introduce nonlinearity.
- ReLU removes negative values by returning zero for them.
- Sigmoid maps values into the range (0, 1).
- Tanh maps values into the range (-1, 1).
- Activation functions serve different purposes; they are not interchangeable in every situation.

## Day 29 Completion Status

**Completed:** Revision of neuron fundamentals, weighted sums, the purpose of activation functions, ReLU, Sigmoid, Tanh, and the distinction between weighted-sum output and activated output.

The concepts were introduced using simple examples and gradual explanations. Transformer architecture, attention, backpropagation, and advanced neural network operations have not yet been covered.

# Day 30: Introduction to Attention and Self-Attention

## 1. Why Attention Is Useful

When processing a sequence of text, a token may need information from other tokens to understand its meaning in context.

For example:

```text
Priya purchased a laptop because she needed it for work.
```

The meaning of a word such as `she` depends on information elsewhere in the sentence.

Attention provides a mechanism for determining which other tokens are relevant and how much information should be gathered from them.

The central idea:

- A token can look at other tokens in the sequence.
- It calculates how relevant those tokens are to its current context.
- It uses the relevance scores to combine information from them.

## 2. Query, Key, and Value

Self-attention uses three representations:

- **Query (Q):** Represents what a token is looking for.
- **Key (K):** Represents information used to determine how relevant a token is to a Query.
- **Value (V):** Represents the information that a token contributes when attention is calculated.

A useful mental model:

| Component | Question |
|---|---|
| Query | What information am I looking for? |
| Key | How relevant is my information to that Query? |
| Value | What information do I contribute? |

Each token has its own Query, Key, and Value representations.

These representations are generated from token representations using learned transformations. The detailed matrix calculations for generating Q, K, and V have not yet been covered.

## 3. Attention Scores Using Query and Key

The Query and Key are compared to calculate an attention score.

A common operation is the dot product:

\[
\text{score}(Q,K)=Q\cdot K
\]

The dot product gives a numerical score indicating how strongly the Query matches the Key.

For example, consider:

\[
Q=[1,2]
\]

\[
K=[3,4]
\]

The dot product is:

\[
(1\times3)+(2\times4)=11
\]

The resulting score is 11.

A higher score generally indicates stronger relevance within this attention calculation.

At this stage, the score is not yet an attention weight.

## 4. Softmax: Converting Scores into Attention Weights

Attention scores are converted into normalized weights using Softmax.

Softmax converts a collection of numerical scores into values that:

- Are between 0 and 1.
- Add up to 1.
- Give relatively higher weights to higher scores.

For example, suppose the scores are:

```text
[2.0, 1.0, 0.5]
```

After applying Softmax, the approximate weights are:

```text
[0.629, 0.231, 0.140]
```

Their sum is approximately:

```text
0.629 + 0.231 + 0.140 = 1.000
```

These weights represent how strongly each corresponding Value contributes to the final result.

Important distinction:

- Attention scores measure Query-Key compatibility.
- Attention weights are the normalized scores produced by Softmax.

## 5. Weighted Sum of Values

Once attention weights are available, they are used to combine the corresponding Values.

The general idea is:

\[
\text{Output}=\sum_i \alpha_i V_i
\]

Where:

- \(\alpha_i\) is the attention weight for a token.
- \(V_i\) is that token's Value.
- The output is the weighted combination of the Values.

Example:

Suppose three tokens have these attention weights:

| Token | Attention weight | Value |
|---|---:|---:|
| Priya | 0.7 | 10 |
| purchased | 0.2 | 20 |
| laptop | 0.1 | 30 |

The weighted sum is:

\[
(0.7\times10)+(0.2\times20)+(0.1\times30)
\]

\[
=7+4+3
\]

\[
=14
\]

The output is 14.

The purpose is to let information from multiple relevant tokens contribute proportionally instead of selecting only one token.

For vector-valued Values, the same operation is performed component by component.

## 6. The Self-Attention Process

The basic process learned during this session:

```text
Input token representations
          |
          v
    Create Q, K, V
          |
          v
Compare Query with Keys
          |
          v
Calculate attention scores
          |
          v
Apply Softmax
          |
          v
Obtain attention weights
          |
          v
Multiply weights by Values
          |
          v
Combine the weighted Values
          |
          v
Contextual representation
```

Each token can perform this process using its own Query.

The resulting representation contains information gathered from other tokens according to the calculated attention weights.

## 7. Important Concepts to Remember

- Query represents what information a token is looking for.
- Key is used to calculate relevance to a Query.
- Value contains the information contributed by a token.
- Dot product is used to calculate Query-Key scores.
- Attention scores are not the same as attention weights.
- Softmax converts scores into normalized attention weights.
- Attention weights determine the contribution of each Value.
- A weighted sum combines information from multiple Values.
- The resulting representation is contextual because it incorporates information from other tokens.

## 8. What Has Not Been Covered Yet

The following concepts remain for subsequent sessions:

- Scaled dot-product attention and the purpose of dividing scores by \(\sqrt{d_k}\).
- Multi-head attention.
- Positional encoding and positional information.
- How attention fits into the complete Transformer architecture.
- The detailed matrix operations used to generate Queries, Keys, and Values.

These topics should be introduced gradually, after the basic self-attention calculation is understood.

## Day 30 Completion Status

**Completed:** Introduction to attention and self-attention, Query-Key-Value concepts, dot-product attention scores, Softmax normalization, attention weights, and weighted Value aggregation.

The session focused on understanding the purpose and flow of self-attention rather than rushing through the full Transformer architecture.

## Next Session

**Day 31: Scaled Dot-Product Attention**

Planned learning sequence:

1. Briefly revise the self-attention process.
2. Understand why attention scores are scaled.
3. Introduce the Key dimension \(d_k\).
4. Understand division by \(\sqrt{d_k}\).
5. Practise a small numerical example.

Continue with one concept at a time. Explain unfamiliar terminology before exercises and verify understanding before advancing.

# Day 31: Scaled Dot-Product Attention

## 1. Why Attention Scores Are Scaled

The dot product between a Query and a Key can become large as the vector dimension increases. Very large differences between attention scores can make Softmax produce an extremely concentrated distribution, where one token receives nearly all the attention weight.

Scaled dot-product attention reduces the magnitude of the raw scores before applying Softmax.

## 2. The Scaling Formula

\[
\text{Scaled Score}=\frac{Q\cdot K}{\sqrt{d_k}}
\]

Where:

- \(Q\) is the Query vector.
- \(K\) is the Key vector.
- \(Q\cdot K\) is their dot product.
- \(d_k\) is the number of components in the Key vector.
- \(\sqrt{d_k}\) is the scaling factor.

The division helps keep score magnitudes more controlled as the Key dimension grows. Under the usual simplifying assumptions, dot-product variance grows with the dimension, so dividing by its square root helps stabilize the score variance and avoid overly saturated Softmax outputs.

## 3. Numerical Practice

Examples completed:

| Key dimension \(d_k\) | Scaling factor \(\sqrt{d_k}\) | Raw score | Scaled score |
|---:|---:|---:|---:|
| 9 | 3 | 36 | 12 |
| 16 | 4 | 48 | 12 |
| 64 | 8 | 48 | 6 |
| 100 | 10 | 100 | 10 |

The standard formula divides by \(\sqrt{d_k}\), not by \(d_k\).

## 4. End-to-End Scaled Attention Exercise

Given:

\[
Q=[1,2,3,4]
\]

Keys:

\[
K_1=[2,1,0,1],\quad
K_2=[1,0,2,1],\quad
K_3=[0,1,1,2]
\]

The raw dot-product scores are:

```text
[8, 11, 13]
```

There are four components in each Key, so:

\[
d_k=4,\quad \sqrt{d_k}=2
\]

Scaled scores:

```text
[4, 5.5, 6.5]
```

Approximate Softmax weights:

```text
[0.0566, 0.2537, 0.6897]
```

Values:

\[
V_1=[2,4],\quad V_2=[4,2],\quad V_3=[6,8]
\]

The weighted Value aggregation is approximately:

\[
O=0.0566V_1+0.2537V_2+0.6897V_3
\]

\[
O\approx[5.2662,\ 6.2514]
\]

This exercise covered the complete scaled dot-product attention pipeline: dot products, scaling, Softmax, and weighted Value aggregation.

## 5. Numerical Stability Note

A numerically stable Softmax implementation can subtract the maximum score from every score before exponentiation. This does not change the resulting Softmax probabilities, but helps avoid unnecessarily large exponentials.

## 6. Important Concepts to Remember

- Raw Query-Key dot products are attention scores.
- Divide each score by \(\sqrt{d_k}\) before Softmax.
- \(d_k\) is the Key vector dimension, not the number of tokens.
- Softmax converts the scaled scores into normalized attention weights.
- The weights combine the corresponding Value vectors.
- Scaling helps prevent Softmax from becoming excessively concentrated as dimensions grow.

## Day 31 Completion Status

**Completed:** Scaled dot-product attention, the meaning of \(d_k\), the reason for scaling by \(\sqrt{d_k}\), Softmax behaviour, numerical stability, and an end-to-end numerical exercise.

---

# Day 32: Multi-Head Attention

## 1. Why Use Multiple Attention Heads?

A single attention operation calculates one attention pattern for a given set of Query, Key, and Value projections.

Multi-head attention runs several attention operations in parallel. Each head has its own learned Query, Key, and Value projections, allowing the model to learn different ways of relating tokens.

Different heads may learn different attention patterns. For example, in a sentence, some heads may respond to nearby words while others may learn longer-range relationships. These are possibilities, not fixed jobs assigned to individual heads.

## 2. Head Dimensions

The model representation has a dimension called `d_model`.

In the standard equal-sized-head setup:

\[
d_k=d_v=\frac{d_{model}}{h}
\]

Where:

- \(d_{model}\) is the model dimension.
- \(h\) is the number of attention heads.
- Each head operates on a smaller per-head dimension.

Examples:

| Model dimension | Number of heads | Dimension per head |
|---:|---:|---:|
| 12 | 3 | 4 |
| 16 | 4 | 4 |
| 8 | 4 | 2 |

For example, four heads that each produce a 2-dimensional output produce an 8-dimensional concatenated result.

## 3. Concatenating Head Outputs

Each head independently calculates an attention output. The head outputs are concatenated (joined end-to-end) along their feature dimensions.

Example:

```text
Head 1: [2, 4]
Head 2: [1, 3]
Head 3: [5, 7]
Head 4: [6, 8]

Concatenated:
[2, 4, 1, 3, 5, 7, 6, 8]
```

The resulting vector has 8 dimensions.

Concatenation is not element-wise addition or averaging. It preserves the values from each head and joins their dimensions.

## 4. Output Projection

After concatenation, the combined vector is passed through a learned output projection, commonly represented by \(W^O\).

For a row-vector representation:

\[
O=HW^O
\]

The projection mixes information from the different head outputs and maps the concatenated representation to the required output dimension. In the standard Transformer setup, this normally returns the representation to `d_model`.

### Matrix Dimension Example

Let the concatenated vector be:

\[
H=[4,2,3,1]
\]

And let the projection matrix be:

\[
W^O=
\begin{bmatrix}
1&2\\
3&1\\
0&2\\
2&3
\end{bmatrix}
\]

The matrix dimensions are:

```text
H:   1 × 4
W:   4 × 2
O:   1 × 2
```

Multiplication gives:

\[
O=HW^O=[12,19]
\]

The number of output columns is the number of columns in the projection matrix. Changing the projection matrix from 4 × 2 to 4 × 5 would produce a 1 × 5 output, provided the inner dimensions still match.

The projection matrix contains learned parameters in a real Transformer; the small values above were chosen only for arithmetic practice.

## 5. Multi-Head Attention Flow

```text
Input token representations
          |
          v
Separate learned Q, K, V projections
          |
          v
Split into multiple attention heads
          |
          v
Each head performs scaled dot-product attention
          |
          v
Head outputs
          |
          v
Concatenate head outputs
          |
          v
Apply learned output projection (W^O)
          |
          v
Final multi-head attention output
```

## 6. Important Concepts to Remember

- Multi-head attention performs several attention operations in parallel.
- Each head has its own learned Q, K, and V projections.
- Heads can learn different attention patterns; their roles are not manually assigned.
- Per-head dimensions are commonly \(d_{model}/h\) when dimensions are evenly divided.
- Head outputs are concatenated, not added or averaged.
- The output projection \(W^O\) mixes information from the concatenated heads.
- Matrix multiplication dimensions must align: the columns of the first matrix must equal the rows of the second.

## Day 32 Completion Status

**Completed:** The purpose of multi-head attention, per-head dimensions, parallel attention heads, concatenation, the output projection, and matrix-dimension reasoning. Numerical exercises included calculating head dimensions, concatenating head outputs, and multiplying a concatenated vector by an output projection matrix.

The goal was to understand the data flow and dimensions, not to derive or implement a complete Transformer from scratch.
