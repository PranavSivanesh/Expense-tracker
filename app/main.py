from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from database import get_db
import models, schemas

app = FastAPI()

@app.post("/categories", response_model=schemas.CategoryResponse)
def create_category(category: schemas.CategoryCreate, db: Session = Depends(get_db)):
    new_category = models.Category(name=category.name)
    db.add(new_category)
    db.commit()
    db.refresh(new_category)
    return new_category

@app.get("/categories", response_model=list[schemas.CategoryResponse])
def get_categories(db: Session = Depends(get_db)):
    viewall = db.query(models.Category).all()
    return viewall

@app.post("/transactions", response_model=schemas.TransactionResponse)
def create_transaction(transaction: schemas.TransactionCreate, db: Session = Depends(get_db)):
    new_transaction = models.Transaction(
        user_id = transaction.user_id,
        category_id = transaction.category_id,
        amount = transaction.amount,
        description = transaction.description,
        date = transaction.date
    )
    db.add(new_transaction)
    db.commit()
    db.refresh(new_transaction)
    return new_transaction

@app.get("/transactions", response_model=list[schemas.TransactionResponse])
def get_transactions(db: Session = Depends(get_db)):
    transaction_all = db.query(models.Transaction).all()
    return transaction_all

@app.delete("/transactions/{transaction_id}")
def delete_transaction(transaction_id: int, db: Session = Depends(get_db)):
    delete_id = db.query(models.Transaction).filter(models.Transaction.id == transaction_id).first()
    if delete_id is None:
        raise HTTPException(status_code = 404, detail = "Transaction not found")
    else:
        db.delete(delete_id)
    
    db.commit()
    return {"Message" : "Transaction Deleted"}

@app.put("/transactions/{transaction_id}", response_model = schemas.TransactionResponse)
def update_transaction(transaction_id: int, transaction: schemas.TransactionUpdate, db: Session = Depends(get_db)):
    update_id = db.query(models.Transaction).filter(models.Transaction.id == transaction_id).first()
    if update_id is None:
        raise HTTPException(status_code = 404, detail = "Transaction ID not found")
    else:
        if transaction.user_id is not None:
            update_id.user_id = transaction.user_id
        if transaction.category_id is not None:
            update_id.category_id = transaction.category_id
        if transaction.amount is not None:
            update_id.amount = transaction.amount
        if transaction.description is not None:
            update_id.description = transaction.description
        if transaction.date is not None:
            update_id.date = transaction.date
        
    db.commit()
    db.refresh(update_id)
    return update_id
    
        