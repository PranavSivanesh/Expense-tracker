from pydantic import BaseModel
from typing import Optional
from datetime import date

class CategoryCreate(BaseModel):
    name : str

class CategoryResponse(BaseModel):
    id : int
    name : str

    class Config:
        from_attributes=True

class TransactionCreate(BaseModel):
    user_id : int
    category_id : int
    amount : float
    description : Optional[str] = None
    date : date

class TransactionResponse(BaseModel):
    id : int
    user_id : int
    category_id : int
    amount : float
    description : Optional[str] = None
    date : date

    class Config:
        from_attributes = True

class TransactionUpdate(BaseModel):
    user_id : Optional[int] = None
    category_id : Optional[int] = None
    amount : Optional[float] = None
    description : Optional[str] = None
    date : Optional[date] = None

class UserCreate(BaseModel):
    email : str
    password : str

class UserResponse(BaseModel):
    id : int
    email : str

    class Config:
        from_attributes = True

class Token(BaseModel):
    access_token : str
    token_type : str