from schema import TransactionCreate,TransactionResponse, TransactionUpdate
from fastapi import FastAPI,status, HTTPException
import database
app = FastAPI()
@app.get("/")
def home():
    return {"message": "API funcionando"}

@app.get("/transactions", response_model=list[TransactionResponse])
def list_transactions():
   transactions  = database.get_transactions()
   if transactions is None:
    raise HTTPException(
        status_code=500,
        detail="Erro ao consultar transações"
    )
   campos = [
    "id",
    "description",
    "amount",
    "category",
    "transaction_type",
    "created_at"
]
   resultado_final = []

   for transacao in transactions:
       resultado = dict(zip(campos, transacao))
       resultado_final.append(resultado)

   return resultado_final
  


@app.post("/transactions", status_code=status.HTTP_201_CREATED, response_model=TransactionResponse)
def create_transaction(transaction: TransactionCreate):
     result = database.insert_transaction(
         transaction.description,
         transaction.amount,
         transaction.category,
         transaction.transaction_type
         )
     if result:
        campos = ["id", "description", "amount", "category", "transaction_type", "created_at"]
        return dict(zip(campos, result))
     else:
         raise HTTPException(
         status_code=500,
         detail="Erro ao criar transação"
       )


@app.put("/transactions/{transaction_id}")
def update_transaction(transaction_id: int, transaction: TransactionUpdate):
    result = database.update_transaction(
        transaction_id,
        transaction.description,
        transaction.amount,
        transaction.category,
        transaction.transaction_type
    )
    if result is True:
        return {"message": "Transação atualizada com sucesso"}

    elif result is False:
        raise HTTPException(
            status_code=404,
            detail="Transação não encontrada"
        )
    else:
        raise HTTPException(
            status_code=500,
            detail="Erro ao atualizar transação"
        )


@app.delete("/transactions/{transaction_id}")
def delete_transaction(transaction_id: int):
    result = database.delete_transaction(transaction_id)
    if result is True:
        return {"message": "Transação excluída com sucesso"}
    elif result is False:
        raise HTTPException(
            status_code=404,
            detail="Transação não encontrada"
        )
    else:
        raise HTTPException(
            status_code=500,
            detail="Erro ao excluir transação"
        )