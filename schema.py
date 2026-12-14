from pydantic import BaseModel, Field
from datetime import datetime
from typing import Literal

class TransactionCreate(BaseModel):
    model_config = {"str_strip_whitespace": True}
    description: str = Field(min_length=1)
    amount: float = Field(gt=0)
    category: str = Field(min_length=1)
    transaction_type: Literal["income", "expense"]


class TransactionResponse(BaseModel):
      id: int
      description: str
      amount: float
      category: str
      transaction_type: str
      created_at: datetime

class TransactionUpdate(BaseModel):
    model_config = {"str_strip_whitespace": True}
    description: str = Field(min_length=1)
    amount: float = Field(gt=0)
    category: str = Field(min_length=1)
    transaction_type: Literal["income", "expense"]