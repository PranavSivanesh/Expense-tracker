from fastapi import FastAPI, Depends, HTTPException
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy.orm import Session
from database import get_db
import models, schemas
import auth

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
def create_transaction(transaction: schemas.TransactionCreate, current_user: models.User = Depends(auth.get_current_user), db: Session = Depends(get_db)):
    new_transaction = models.Transaction(
        user_id = current_user.id,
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
def get_transactions(current_user: models.User = Depends(auth.get_current_user), db: Session = Depends(get_db)):
    transaction_all = db.query(models.Transaction).filter(models.Transaction.user_id == current_user.id).all()
    return transaction_all

@app.delete("/transactions/{transaction_id}")
def delete_transaction(transaction_id: int, current_user: models.User = Depends(auth.get_current_user), db: Session = Depends(get_db)):
    delete_id = db.query(models.Transaction).filter(models.Transaction.id == transaction_id).first()
    if delete_id is None:
        raise HTTPException(status_code = 404, detail = "Transaction not found")
    else:
        if delete_id.user_id != current_user.id:
            raise HTTPException(status_code=403, detail = "Not authorized to delete this transaction")
        db.delete(delete_id)
    
    db.commit()
    return {"Message" : "Transaction Deleted"}

@app.put("/transactions/{transaction_id}", response_model = schemas.TransactionResponse)
def update_transaction(transaction_id: int, transaction: schemas.TransactionUpdate, current_user: models.User = Depends(auth.get_current_user), db: Session = Depends(get_db)):
    update_id = db.query(models.Transaction).filter(models.Transaction.id == transaction_id).first()
    if update_id is None:
        raise HTTPException(status_code = 404, detail = "Transaction ID not found")
    else:
        if update_id.user_id != current_user.id:
            raise HTTPException(status_code=403, detail="Not Authorized to update this transaction")
        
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
    
@app.post("/register", response_model=schemas.UserResponse)
def registerUser(user: schemas.UserCreate, db: Session = Depends(get_db)):
    mail = db.query(models.User).filter(models.User.email == user.email).first()
    if mail is not None:
        raise HTTPException(status_code = 400, detail = "User already Exists with the provided email!")
    else:
        new_user = models.User(
            email = user.email,
            hashed_password =  auth.hash_password(user.password)
        )
        db.add(new_user)

    db.commit()
    db.refresh(new_user)
    return new_user

@app.post("/login", response_model=schemas.Token)
def login(form_data: OAuth2PasswordRequestForm = Depends(), db: Session = Depends(get_db)):
    mail_exists = db.query(models.User).filter(models.User.email == form_data.username).first()

    if mail_exists is None:
        raise HTTPException(status_code = 401, detail = "Incorrect email or password")
    else:
        right_pass = auth.verify_password(form_data.password, mail_exists.hashed_password)
        if right_pass is False:
            raise HTTPException(status_code=401, detail = "Incorrect email or password")
        token = auth.create_access_token({"sub":mail_exists.email})
    
    return {"access_token" : token, "token_type" : "bearer"}