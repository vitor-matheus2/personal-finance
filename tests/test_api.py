from fastapi.testclient import TestClient
from main import app

client = TestClient(app)

def test_home():
    response = client.get("/")
    assert response.status_code == 200
    assert response.json() == {"message": "API funcionando"}



def test_list_transactions(test_db):
    response = client.get("/transactions")
    assert response.status_code == 200
    assert isinstance(response.json(), list)


def test_create_transaction(test_db):
    transaction_data = {
        "description": "Teste API",
        "amount": 100,
        "category": "Teste",
        "transaction_type": "income"
    }
    response = client.post("/transactions", json=transaction_data)
    assert response.status_code == 201
    assert response.json()["amount"] == transaction_data["amount"]
    assert response.json()["description"] == transaction_data["description"]
    assert response.json()["category"] == transaction_data["category"]
    assert response.json()["transaction_type"] == transaction_data["transaction_type"]


def test_update_transaction(test_db):
    response =client.post("/transactions", json={
        "description": "Teste API",
        "amount": 100,
        "category": "Teste",
        "transaction_type": "income"
    })
    transaction_id = response.json()["id"]
    response = client.put(
    f"/transactions/{transaction_id}",
    json={
        "description": "Teste API Atualizado",
        "amount": 150,
        "category": "Teste Atualizado",
        "transaction_type": "expense"
    }
    )
    assert response.status_code == 200
    response = client.get("/transactions")
    transactions = response.json()
    assert transactions[0]["description"] == "Teste API Atualizado"
    assert transactions[0]["amount"] == 150



def test_delete_transaction(test_db):
     response = client.post("/transactions", json={
      "description": "Teste API",
      "amount": 100,
      "category": "Teste",
      "transaction_type": "income"
    })
     transaction_id = response.json()["id"]
     response = client.delete(f"/transactions/{transaction_id}")
     assert response.status_code == 200
     response = client.get("/transactions")
     transactions = response.json()
     assert len(transactions) == 0


def test_update_transaction_not_found(test_db):
    response = client.put(
        "/transactions/9999",
        json={
            "description": "Teste API Atualizado",
            "amount": 150,
            "category": "Teste Atualizado",
            "transaction_type": "expense"
        }
    )
    assert response.status_code == 404
    assert response.json()["detail"] == "Transação não encontrada"


def test_delete_transaction_not_found(test_db):
    response = client.delete("/transactions/9999")
    assert response.status_code == 404
    assert response.json()["detail"] == "Transação não encontrada"


def test_update_transaction_database_error(test_db, monkeypatch):
    def mock_update(*args):
        return None

    monkeypatch.setattr("database.update_transaction", mock_update)
    response = client.put("/transactions/99999", json={
        "description": "Teste API Atualizado",
        "amount": 150,
        "category": "Teste Atualizado",
        "transaction_type": "expense"
    })
    assert response.status_code == 500
    assert response.json()["detail"] == "Erro ao atualizar transação"


def test_delete_transaction_database_error(test_db, monkeypatch):
    def mock_delete(*args):
        return None

    monkeypatch.setattr("database.delete_transaction", mock_delete)
    response = client.delete("/transactions/99999")
    assert response.status_code == 500
    assert response.json()["detail"] == "Erro ao excluir transação"


def test_list_transactions_database_error(test_db, monkeypatch):
    def mock_get(*args):
        return None

    monkeypatch.setattr("database.get_transactions", mock_get)
    response = client.get("/transactions")
    assert response.status_code == 500
    assert response.json()["detail"] == "Erro ao consultar transações"



def test_create_transaction_database_error(test_db, monkeypatch):
    def mock_insert(*args):
        return False

    monkeypatch.setattr("database.insert_transaction", mock_insert)
    transaction_data = {
        "description": "Teste API",
        "amount": 100,
        "category": "Teste",
        "transaction_type": "income"
    }
    response = client.post("/transactions", json=transaction_data)
    assert response.status_code == 500
    assert response.json()["detail"] == "Erro ao criar transação"