import pytest
from main import app
from fastapi.testclient import TestClient
from fastapi import status
from database.dependencies import get_db, get_test_db
from database.session import TestSessionLocal
from database.models import Expense, User

@pytest.fixture(autouse=True)
def override_dependencies():
    app.dependency_overrides[get_db] = get_test_db

    yield

    app.dependency_overrides.clear()

@pytest.fixture
def client():
    return TestClient(app)

attempted_ids = []



@pytest.fixture
def example_expense():
    session = TestSessionLocal()
    expense_ids = ()
    

    try:
        user = session.query(User).first()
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

        session.add_all([expense1, expense2])
        session.commit()

        expense_ids = (expense1.id, expense2.id)

        yield expense_ids

    finally:
        try:
            session.expire_all()

            for expense_id in expense_ids:
                expense = session.get(Expense, expense_id)

                if expense is not None:
                    session.delete(expense)

            session.commit()

        finally:
            session.close()

def test_get_expenses(client,example_expense):
    id_1,id_2 = example_expense
    
    response = client.get("/expenses")

    assert response.status_code == status.HTTP_200_OK

    data = response.json()
    assert isinstance(data, list)

    expense_ids = []
    for expense in data:
        expense_ids.append(expense["id"])

    sorted_ids = sorted(expense_ids)
    assert expense_ids == sorted_ids
    assert id_1 in expense_ids
    assert id_2 in expense_ids
    assert expense_ids == sorted(expense_ids)


def test_get_expense_by_id(client,example_expense):
    id_1, _ = example_expense
    response = client.get(f"/expenses/{id_1}")
    assert response.status_code == status.HTTP_200_OK
    response = client.get("/expenses/99999")
    assert response.status_code == status.HTTP_404_NOT_FOUND

def test_create_expense(client, example_expense):
    data = {
        "title": "Test coffee",
        "amount": 120,
        "category": "Food"
    }

    response = client.post("/expenses", json=data)

    assert response.status_code == status.HTTP_201_CREATED

    expense = response.json()

    try:
        assert data["title"] == expense["title"]
        assert data["amount"] == expense["amount"]
        assert data["category"].lower() == expense["category"]

    finally:
        cleanup_session = TestSessionLocal()

        try:
            created_expense = cleanup_session.get(
                Expense, expense["id"]
            )

            if created_expense is not None:
                cleanup_session.delete(created_expense)
                cleanup_session.commit()

        finally:
            cleanup_session.close()


def test_create_expense_invalid_amount(client,example_expense):
    data = {
        "title":"Test coffee", 
        "amount": 0, 
        "category":"food" 
        }
    response = client.post("/expenses",json=data)
    assert response.status_code == status.HTTP_422_UNPROCESSABLE_CONTENT

def test_create_expense_invalid_title(client,example_expense):
    data = {
        "title":" ", 
        "amount": 50, 
        "category":"food" 
        }
    response = client.post("/expenses",json=data)
    assert response.status_code == status.HTTP_422_UNPROCESSABLE_CONTENT

def test_create_expense_invalid_category(client,example_expense):
    data = {
        "title":"abc", 
        "amount": 50, 
        "category":" " 
        }
    response = client.post("/expenses",json=data)
    assert response.status_code == status.HTTP_422_UNPROCESSABLE_CONTENT


def test_delete_expense_by_id(client,example_expense):
    id_1, _ = example_expense
    response = client.delete(f"/expenses/{id_1}")
    assert response.status_code == status.HTTP_204_NO_CONTENT
    response = client.delete(f"/expenses/{id_1}")
    assert response.status_code == status.HTTP_404_NOT_FOUND
    response = client.delete("/expenses/anc")
    assert response.status_code == status.HTTP_422_UNPROCESSABLE_CONTENT

def test_patch_update_by_id(client,example_expense):
    id_1, _ = example_expense
    data = {"title" : "Beast Coffee"}
    response = client.patch(f"/expenses/{id_1}", json = data)
    assert response.status_code == status.HTTP_200_OK
    assert response.json()["title"] == "Beast Coffee"
    assert response.json()["id"] == id_1

def test_patch_update_by_id_empty_body(client,example_expense):
    id_1, _ = example_expense
    data = {}
    response = client.patch(f"/expenses/{id_1}", json = data)
    assert response.status_code == status.HTTP_400_BAD_REQUEST

def test_patch_update_by_id_non_existing_id(client,example_expense):
    data = {"title" : "Beast Coffee"}
    response = client.patch("/expenses/9999", json = data)
    assert response.status_code == status.HTTP_404_NOT_FOUND

def test_patch_update_by_id_invalid_id(client,example_expense):
    data = {"title" : "Beast Coffee"}
    response = client.patch("/expenses/abc", json = data)
    assert response.status_code == status.HTTP_422_UNPROCESSABLE_CONTENT

def test_patch_update_by_id_invalid_amount(client, example_expense):
    id_1 = example_expense[0]
    data = {"amount" : -100 }
    response = client.patch(f"/expenses/{id_1}",json = data)
    assert response.status_code == status.HTTP_422_UNPROCESSABLE_CONTENT
    get_response = client.get(f"/expenses/{id_1}")
    assert get_response.status_code == status.HTTP_200_OK
    assert get_response.json()["title"] == "Test coffee"
    assert get_response.json()["amount"] == 120

def test_put_update(client, example_expense):
    id_1, _ = example_expense
    data = {
        "title":"Test coffee", 
        "amount": 40, 
        "category":"food" 
    }
    response = client.put(f"/expenses/{id_1}", json=data)
    assert response.status_code == status.HTTP_200_OK
    assert response.json()["title"] == "Test coffee"
    assert response.json()["amount"] == 40
    assert response.json()["category"] == "food"

    get_response = client.get(f"/expenses/{id_1}")

    assert get_response.status_code == status.HTTP_200_OK
    assert get_response.json()["title"] == "Test coffee"
    assert get_response.json()["amount"] == 40
    assert get_response.json()["category"] == "food"
    
