from unittest.mock import MagicMock
import database
import psycopg
from database import get_transactions, insert_transaction


def test_get_transactions_returns_list(monkeypatch):
      mock_conn = MagicMock()
      mock_conn.__enter__.return_value = mock_conn
      mock_cursor = mock_conn.cursor.return_value.__enter__.return_value
      mock_cursor.fetchall.return_value = []
      monkeypatch.setattr(database, "get_connection", lambda: mock_conn )
      list_transactions = get_transactions()
      assert list_transactions == []



def test_get_transactions_returns_transactions(monkeypatch):
       mock_conn = MagicMock()
       mock_conn.__enter__.return_value = mock_conn
       mock_cursor = mock_conn.cursor.return_value.__enter__.return_value
       mock_cursor.fetchall.return_value = [(1, "salario", 2000, "renda", "income", "2026-11-01"),
                                            (2, "mercado", 150, "alimentacao", "expense", "2026-11-17")]
       monkeypatch.setattr(database, "get_connection", lambda: mock_conn )
       list_transactions = get_transactions()
       assert len(list_transactions) == 2
      
def test_get_transactions_returns_none_when_database_fails(monkeypatch):
          monkeypatch.setattr(database, "get_connection", error)
          list_transactions = get_transactions()
          assert list_transactions is None

def error():
        raise psycopg.OperationalError("Falha na conexão")

def  test_insert_transaction_returns_false_when_database_fails(monkeypatch):
        mock_conn = MagicMock()
        mock_conn.__enter__.return_value = mock_conn
        mock_cursor = mock_conn.cursor.return_value.__enter__.return_value
        mock_cursor.execute.side_effect = psycopg.Error("Erro simulado")
        monkeypatch.setattr(database, "get_connection", lambda: mock_conn )
        insert_transactions = insert_transaction("salario", 2000, "renda", "income")
        assert insert_transactions is False
        mock_cursor.execute.assert_called_once_with(
        """INSERT INTO transactions (description, amount, category, transaction_type)
        VALUES (%s, %s, %s, %s)
        RETURNING id, description, amount, category, transaction_type, created_at;""",
        ("salario", 2000, "renda", "income")
        )

def test_insert_transaction_closes_cursor(monkeypatch):
    mock_conn = MagicMock()
    mock_conn.__enter__.return_value = mock_conn

    mock_cursor = mock_conn.cursor.return_value.__enter__.return_value

    monkeypatch.setattr(database, "get_connection", lambda: mock_conn)

    insert_transaction("salario", 2000, "renda", "income")

    mock_conn.cursor.return_value.__exit__.assert_called_once()


def test_insert_transaction_rollbacks_when_database_fails(monkeypatch):
    mock_conn = MagicMock()
    mock_conn.__enter__.return_value = mock_conn

    mock_cursor = mock_conn.cursor.return_value.__enter__.return_value
    mock_cursor.execute.side_effect = psycopg.Error("Erro simulado")

    def connection_context():
        return mock_conn

    monkeypatch.setattr(database, "get_connection", connection_context)

    insert_transaction("salario", 2000, "renda", "income")

    mock_conn.__exit__.assert_called_once()

    assert mock_conn.__exit__.call_args[0][0] is psycopg.Error


def test_update_transaction_returns_true(monkeypatch):
    mock_conn = MagicMock()
    mock_conn.__enter__.return_value = mock_conn

    mock_cursor = mock_conn.cursor.return_value.__enter__.return_value
    mock_cursor.rowcount = 1

    monkeypatch.setattr(database, "get_connection", lambda: mock_conn)

    result = database.update_transaction(
        1, "salario", 2000, "renda", "income"
    )

    assert result is True


def test_update_transaction_returns_false_when_not_found(monkeypatch):
    mock_conn = MagicMock()
    mock_conn.__enter__.return_value = mock_conn

    mock_cursor = mock_conn.cursor.return_value.__enter__.return_value
    mock_cursor.rowcount = 0

    monkeypatch.setattr(database, "get_connection", lambda: mock_conn)

    result = database.update_transaction(
        1, "salario", 2000, "renda", "income"
    )

    assert result is False


def test_update_transaction_returns_none_when_database_fails(monkeypatch):
    mock_conn = MagicMock()
    mock_conn.__enter__.return_value = mock_conn

    mock_cursor = mock_conn.cursor.return_value.__enter__.return_value
    mock_cursor.execute.side_effect = psycopg.Error("Erro simulado")

    monkeypatch.setattr(database, "get_connection", lambda: mock_conn)

    result = database.update_transaction(
        1, "salario", 2000, "renda", "income"
    )

    assert result is None



def test_delete_transaction_returns_true(monkeypatch):
      mock_conn = MagicMock()
      mock_conn.__enter__.return_value = mock_conn

      mock_cursor = mock_conn.cursor.return_value.__enter__.return_value
      mock_cursor.rowcount = 1
      
      monkeypatch.setattr(database, "get_connection", lambda: mock_conn)
      
      result = database.delete_transaction(
              1)
      assert result is True

def test_delete_transaction_returns_false_when_not_found(monkeypatch):
      mock_conn = MagicMock()
      mock_conn.__enter__.return_value = mock_conn
      
      mock_cursor = mock_conn.cursor.return_value.__enter__.return_value
      mock_cursor.rowcount = 0
            
      monkeypatch.setattr(database, "get_connection", lambda: mock_conn)
            
      result = database.delete_transaction(
                    1)
      assert result is False

def test_delete_transaction_returns_none_when_database_fails(monkeypatch):
      mock_conn = MagicMock()
      mock_conn.__enter__.return_value = mock_conn
      
      mock_cursor = mock_conn.cursor.return_value.__enter__.return_value
      mock_cursor.execute.side_effect = psycopg.Error("Erro simulado")
            
      monkeypatch.setattr(database, "get_connection", lambda: mock_conn)
            
      result = database.delete_transaction(
                    1)
      assert result is None      

def test_get_connection(monkeypatch):
    mock_connect = MagicMock()

    monkeypatch.setattr(
        database.psycopg,
        "connect",
        mock_connect
    )

    result = database.get_connection()

    assert result == mock_connect.return_value

    mock_connect.assert_called_once_with(
        host=database.host,
        port=database.port,
        dbname=database.database,
        user=database.user,
        password=database.password
    )