from fastapi.testclient import TestClient

from myfastapi.main import app

client = TestClient(app)


def test_read_root():
    response = client.get("/")
    assert response.status_code == 200
    assert response.json() == {"Hello": "World"}


def test_read_item():
    response = client.get("/items/5?q=hola")
    assert response.status_code == 200
    assert response.json() == {"item_id": 5, "q": "hola"}


def test_read_item_without_query():
    response = client.get("/items/5")
    assert response.status_code == 200
    assert response.json() == {"item_id": 5, "q": None}


def test_read_item_invalid_id():
    response = client.get("/items/abc")
    assert response.status_code == 422  # error de validación


def test_update_item():
    payload = {"name": "Laptop", "price": 999.99, "is_offer": True}
    response = client.put("/items/1", json=payload)
    assert response.status_code == 200
    assert response.json() == {"item_name": "Laptop", "item_id": 1}


def test_update_item_missing_field():
    payload = {"name": "Laptop"}  # falta price
    response = client.put("/items/1", json=payload)
    assert response.status_code == 422