
import pytest
import database
from decimal import Decimal



def test_insert_and_get_transactions_with_real_database(test_db):
    result = database.insert_transaction(
        "Salário",
        Decimal("2500.00"),
        "Renda",
        "income"
    )

    assert result[1:5] == (
    "Salário",
    Decimal("2500.00"),
    "Renda",
    "income"
)

    transactions = database.get_transactions()

    assert len(transactions) == 1
    assert transactions[0][1] == "Salário"
    assert transactions[0][2] == Decimal("2500.00")
    assert transactions[0][3] == "Renda"
    assert transactions[0][4] == "income"
 


def test_update_transaction_with_real_database(test_db):
    database.insert_transaction(
        "Salário",
        Decimal("2500.00"),
        "Renda",
        "income"
    )

    transactions = database.get_transactions()
    transaction_id = transactions[0][0]

    result = database.update_transaction(
        transaction_id,
        "Salário atualizado",
        Decimal("3000.00"),
        "Renda",
        "income"
    )

    assert result is True

    updated_transactions = database.get_transactions()

    assert updated_transactions[0][1] == "Salário atualizado"
    assert updated_transactions[0][2] == Decimal("3000.00")




def test_delete_transaction_with_real_database(test_db):
    database.insert_transaction(
        "Salário",
        Decimal("2500.00"),
        "Renda",
        "income"
    )

    transactions = database.get_transactions()
    transaction_id = transactions[0][0]

    result = database.delete_transaction(transaction_id)

    assert result is True

    updated_transactions = database.get_transactions()

    assert len(updated_transactions) == 0



def test_update_transaction_not_found(test_db):
    result = database.update_transaction(
        999999,
        "Salário",
        Decimal("3000.00"),
        "Renda",
        "income"
    )

    assert result is False


def test_delete_transaction_not_found(test_db):
    result = database.delete_transaction(999999)

    assert result is False


def test_insert_two_transactions(test_db):
      result = database.insert_transaction(
            "Salário",Decimal("2500.00"),"Renda","income"
        )

      result2 = database.insert_transaction(
          "Mercado", Decimal("200.00"), "Gasto", "expense"
      )
      assert result[1:5] == (
       "Salário",
       Decimal("2500.00"),
       "Renda",
       "income"
    )

      assert result2[1:5] == (
       "Mercado",
        Decimal("200.00"),
       "Gasto",
       "expense"
       ) 
      transactions = database.get_transactions()
      
      assert len(transactions) == 2
      assert transactions[0][1] == "Salário"
      assert transactions[0][2] == Decimal("2500.00")
      assert transactions[0][3] == "Renda"
      assert transactions[0][4] == "income"
      assert transactions[1][1] == "Mercado"
      assert transactions[1][2] == Decimal("200.00")
      assert transactions[1][3] == "Gasto"
      assert transactions[1][4] == "expense"


def test_insert_transaction_returns_true(test_db):
     result = database.insert_transaction(
            "Salário",
            Decimal("2500.00"),
            "Renda",
            "income"
        )
     assert result[1:5] == (
     "Salário",
      Decimal("2500.00"),
      "Renda",
      "income"
    )

def test_insert_transaction_returns_false_when_description_is_none(test_db):
     result = database.insert_transaction(
                None,
                Decimal("2500.00"),
                "Renda",
                "income"
            )
     
     assert result is False