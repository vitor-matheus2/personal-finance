
import pytest
import database


def clear_transactions():
    conn = database.get_connection()
    try:
        with conn:
            with conn.cursor() as cur:
                if database.database == "personal_finance_test":
                    cur.execute("TRUNCATE TABLE transactions RESTART IDENTITY;")
                else:
                    raise ValueError(
                        "Operação bloqueada: banco de dados não é o banco de testes."
                    )
    finally:
        conn.close()


@pytest.fixture
def test_db(monkeypatch):
    monkeypatch.setattr(database, "database", "personal_finance_test")

    clear_transactions()

    yield

    clear_transactions()
